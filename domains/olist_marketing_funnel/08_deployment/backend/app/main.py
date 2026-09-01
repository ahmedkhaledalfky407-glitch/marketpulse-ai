from __future__ import annotations

import csv
import io
import json
import os
import sqlite3
import uuid
from contextlib import asynccontextmanager, contextmanager
from datetime import date, datetime, timedelta, timezone
from functools import lru_cache
from pathlib import Path
from typing import Any, Literal

import joblib
import pandas as pd
from fastapi import FastAPI, File, HTTPException, Query, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ConfigDict, Field

DEPLOYMENT = Path(__file__).resolve().parents[2]
DOMAIN = DEPLOYMENT.parent
REPO = DOMAIN.parents[1]
ARTIFACTS = DOMAIN / "06_machine_learning" / "artifacts"
DATASET = REPO / "datasets" / "processed" / "processed" / "marketing_funnel" / "mql_unified_analytical_dataset.csv"
RAW_LEADS = REPO / "datasets" / "raw" / "marketing funnel" / "olist_marketing_qualified_leads_dataset.csv"
RAW_DEALS = REPO / "datasets" / "raw" / "marketing funnel" / "olist_closed_deals_dataset.csv"
DB_PATH = Path(os.getenv("COPILOT_DB_PATH", str(DEPLOYMENT / "backend" / "data" / "copilot.db")))
FEATURES = ["landing_page_id", "origin", "contact_year", "contact_month", "contact_quarter", "contact_dayofweek", "contact_weekend", "channel_name", "has_declared_revenue"]
LEAKAGE_FIELDS = ["seller_id", "sdr_id", "sr_id", "won_date", "business_segment", "lead_type", "lead_behaviour_profile", "business_type", "declared_monthly_revenue", "time_to_close_days", "mql_id", "first_contact_date", "is_converted"]
PRIORITY_WEIGHTS = {"conversion": 0.60, "urgency": 0.25, "engagement": 0.15}


def utcnow() -> str:
    return datetime.now(timezone.utc).isoformat()


@contextmanager
def db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys=ON")
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


@lru_cache(maxsize=1)
def artifacts():
    pipeline = joblib.load(ARTIFACTS / "conversion_pipeline.joblib")
    metrics = json.loads((ARTIFACTS / "metrics_report.json").read_text(encoding="utf-8"))
    card = json.loads((ARTIFACTS / "model_card.json").read_text(encoding="utf-8"))
    actual = list(getattr(pipeline, "feature_names_in_", []))
    if actual != FEATURES:
        raise RuntimeError(f"Model feature contract changed: {actual}")
    card_features = card.get("features", {}).get("names", [])
    if card_features != FEATURES:
        raise RuntimeError(f"Model-card feature contract changed: {card_features}")
    classifier_name = type(pipeline.named_steps["classifier"]).__name__
    card_algorithm = card.get("algorithm", "").split(" ", 1)[0]
    if classifier_name != card_algorithm:
        raise RuntimeError(
            f"Artifact/model-card algorithm mismatch: {classifier_name} != {card_algorithm}"
        )
    if metrics.get("selection", {}).get("selected_model") != card.get("selection", {}).get("selected"):
        raise RuntimeError("Metrics/model-card selection mismatch")
    if metrics.get("threshold_policy", {}).get("uses_test_labels") is not False:
        raise RuntimeError("Operating threshold must not be selected with test labels")
    return pipeline, metrics, card


def model_row(source: dict[str, Any]) -> dict[str, str]:
    forbidden = set(source) & set(LEAKAGE_FIELDS)
    if forbidden:
        raise ValueError(f"Outcome or identifier fields are not accepted: {', '.join(sorted(forbidden))}")
    now = datetime.now(timezone.utc)
    origin = str(source.get("origin") or "unknown")
    year = int(source.get("contact_year") or now.year)
    month = int(source.get("contact_month") or now.month)
    return {
        "landing_page_id": str(source.get("landing_page_id") or "unknown"),
        "origin": origin,
        "contact_year": str(year),
        "contact_month": str(month),
        "contact_quarter": str(source.get("contact_quarter") or ((month - 1) // 3 + 1)),
        "contact_dayofweek": str(source.get("contact_dayofweek") if source.get("contact_dayofweek") is not None else now.weekday()),
        "contact_weekend": str(source.get("contact_weekend") if source.get("contact_weekend") is not None else int(now.weekday() >= 5)),
        "channel_name": str(source.get("channel_name") or origin.replace("_", " ").title()),
        "has_declared_revenue": str(source.get("has_declared_revenue") if source.get("has_declared_revenue") is not None else 0),
    }


def score(payload: dict[str, Any]) -> float:
    pipeline, _, _ = artifacts()
    row = model_row(payload)
    return float(pipeline.predict_proba(pd.DataFrame([row], columns=FEATURES))[0, 1])


def engagement_score(lead_id: int, conn: sqlite3.Connection) -> int:
    rows = conn.execute("SELECT kind FROM activities WHERE lead_id=?", (lead_id,)).fetchall()
    points = {"call": 12, "email": 8, "note": 4, "contacted": 15, "interested": 30, "followup": 10}
    return min(100, sum(points.get(r["kind"], 5) for r in rows)) if rows else 0


def operational_values(row: sqlite3.Row, conn: sqlite3.Connection) -> dict[str, Any]:
    engagement = engagement_score(row["id"], conn)
    status = row["status"]
    follow = row["next_follow_up_at"]
    now = datetime.now(timezone.utc)
    if status in ("converted", "not_interested", "nurture"):
        urgency = 0
    elif follow:
        due = datetime.fromisoformat(follow.replace("Z", "+00:00"))
        urgency = 100 if due < now else 80 if due.date() == now.date() else 35
    elif not row["last_contact_at"]:
        urgency = 75
    else:
        urgency = 45
    conv = round(row["conversion_score"] * 100, 1)
    priority = round(PRIORITY_WEIGHTS["conversion"] * conv + PRIORITY_WEIGHTS["urgency"] * urgency + PRIORITY_WEIGHTS["engagement"] * engagement, 1)
    tier = "high" if priority >= 60 else "medium" if priority >= 35 else "low"
    if status == "converted": action = "Handoff complete"
    elif status == "not_interested": action = "No further action"
    elif status == "nurture": action = "Continue nurture"
    elif follow and urgency == 100: action = "Follow up now"
    elif conv >= 55 and not row["last_contact_at"]: action = "Call now"
    elif conv >= 25 and not row["last_contact_at"]: action = "Contact today"
    elif conv < 12 and engagement < 20: action = "Add to nurture"
    else: action = "Review and follow up"
    return {"conversion_score": conv, "engagement_score": engagement, "priority_score": priority, "priority": tier, "next_best_action": action, "urgency_score": urgency}


def lead_dict(row: sqlite3.Row, conn: sqlite3.Connection) -> dict[str, Any]:
    data = dict(row)
    data.update(operational_values(row, conn))
    data["known_outcome"] = None if row["known_outcome"] is None else bool(row["known_outcome"])
    return data


def init_db(seed: bool = True):
    with db() as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS leads (
          id INTEGER PRIMARY KEY, mql_id TEXT UNIQUE NOT NULL, display_name TEXT NOT NULL,
          email TEXT, phone TEXT, owner TEXT, origin TEXT NOT NULL, landing_page_id TEXT NOT NULL,
          channel_name TEXT NOT NULL, first_contact_date TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'new',
          conversion_score REAL NOT NULL, known_outcome INTEGER, is_demo INTEGER NOT NULL DEFAULT 0,
          last_contact_at TEXT, next_follow_up_at TEXT, created_at TEXT NOT NULL, updated_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS activities (
          id INTEGER PRIMARY KEY, lead_id INTEGER NOT NULL REFERENCES leads(id) ON DELETE CASCADE,
          kind TEXT NOT NULL, note TEXT, created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS followups (
          id INTEGER PRIMARY KEY, lead_id INTEGER NOT NULL REFERENCES leads(id) ON DELETE CASCADE,
          due_at TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'open', note TEXT, created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS score_history (
          id INTEGER PRIMARY KEY, lead_id INTEGER NOT NULL REFERENCES leads(id) ON DELETE CASCADE,
          score REAL NOT NULL, event TEXT NOT NULL, is_demo INTEGER NOT NULL DEFAULT 0, created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS imports (id INTEGER PRIMARY KEY, filename TEXT NOT NULL, total INTEGER, accepted INTEGER, rejected INTEGER, created_at TEXT NOT NULL);
        """)
        if not seed or conn.execute("SELECT COUNT(*) FROM leads").fetchone()[0]:
            return
        frame = pd.read_csv(DATASET)
        pipeline, _, _ = artifacts()
        X = frame[FEATURES].copy()
        for col in FEATURES:
            X[col] = X[col].fillna("unknown").astype(str)
        probs = pipeline.predict_proba(X)[:, 1]
        created = utcnow()
        values = []
        for idx, (record, probability) in enumerate(zip(frame.to_dict("records"), probs), 1):
            origin = "unknown" if pd.isna(record.get("origin")) else str(record["origin"])
            landing = "unknown" if pd.isna(record.get("landing_page_id")) else str(record["landing_page_id"])
            channel = "Unknown" if pd.isna(record.get("channel_name")) else str(record["channel_name"])
            values.append((record["mql_id"], f"Lead {idx:04d}", origin, landing, channel, str(record["first_contact_date"]), "converted" if record["is_converted"] else "new", float(probability), int(record["is_converted"]), created, created))
        conn.executemany("INSERT INTO leads(mql_id,display_name,origin,landing_page_id,channel_name,first_contact_date,status,conversion_score,known_outcome,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?,?,?)", values)
        ids = conn.execute("SELECT id,conversion_score FROM leads").fetchall()
        conn.executemany("INSERT INTO score_history(lead_id,score,event,created_at) VALUES(?,?,?,?)", [(r["id"], r["conversion_score"] * 100, "Initial model prediction", created) for r in ids])


class ScorePayload(BaseModel):
    model_config = ConfigDict(extra="forbid")
    landing_page_id: str = "unknown"
    origin: str = "unknown"
    contact_year: int | None = None
    contact_month: int | None = Field(None, ge=1, le=12)
    contact_quarter: int | None = Field(None, ge=1, le=4)
    contact_dayofweek: int | None = Field(None, ge=0, le=6)
    contact_weekend: int | None = Field(None, ge=0, le=1)
    channel_name: str | None = None
    has_declared_revenue: int = Field(0, ge=0, le=1)


class ActivityPayload(BaseModel):
    kind: Literal["call", "email", "note", "contacted", "interested", "not_interested", "converted", "followup", "nurture"]
    note: str | None = Field(None, max_length=2000)


class FollowupPayload(BaseModel):
    due_at: datetime
    note: str | None = Field(None, max_length=1000)


class LeadPatch(BaseModel):
    model_config = ConfigDict(extra="forbid")
    owner: str | None = Field(None, max_length=100)
    status: Literal["new", "contacted", "interested", "nurture", "not_interested", "converted"] | None = None
    display_name: str | None = Field(None, max_length=200)


class LeadCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str = Field(min_length=2, max_length=200)
    email: str | None = Field(None, max_length=254)
    phone: str | None = Field(None, max_length=40)
    owner: str | None = Field(None, max_length=100)
    origin: str = Field(min_length=2, max_length=100)
    landing_page_id: str = Field(default="unknown", max_length=200)
    first_contact_date: date


class CampaignPrediction(BaseModel):
    model_config = ConfigDict(extra="forbid")
    origin: str = Field(min_length=2, max_length=100)
    landing_page_id: str = Field(default="unknown", max_length=200)
    campaign_date: date
    planned_leads: int = Field(ge=1, le=100_000)


@asynccontextmanager
async def lifespan(_: FastAPI):
    artifacts()
    init_db()
    yield


app = FastAPI(title="Marketing Funnel API", version="1.0.0", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"], allow_methods=["*"], allow_headers=["*"])


@app.get("/api/health")
def health():
    return {"status": "healthy", "model_loaded": bool(artifacts()[0]), "dataset_found": DATASET.exists()}


@app.get("/api/leads")
def list_leads(q: str = "", priority: str = "", status: str = "", source: str = "", owner: str = "", limit: int = Query(100, le=500), offset: int = 0):
    with db() as conn:
        clauses, params = [], []
        if q:
            clauses.append("(mql_id LIKE ? OR display_name LIKE ? OR email LIKE ? OR phone LIKE ?)"); params += [f"%{q}%"] * 4
        if status: clauses.append("status=?"); params.append(status)
        if source: clauses.append("origin=?"); params.append(source)
        if owner: clauses.append("owner=?"); params.append(owner)
        where = " WHERE " + " AND ".join(clauses) if clauses else ""
        rows = conn.execute(f"SELECT * FROM leads{where} ORDER BY updated_at DESC LIMIT ? OFFSET ?", (*params, limit, offset)).fetchall()
        items = [lead_dict(r, conn) for r in rows]
        if priority: items = [x for x in items if x["priority"] == priority]
        total = conn.execute(f"SELECT COUNT(*) FROM leads{where}", params).fetchone()[0]
        return {"items": items, "total": total, "limit": limit, "offset": offset}


@app.post("/api/leads", status_code=201)
def add_lead(payload: LeadCreate):
    if payload.email and "@" not in payload.email:
        raise HTTPException(422, "Enter a valid email address")
    contact = payload.first_contact_date
    features = {
        "landing_page_id": payload.landing_page_id,
        "origin": payload.origin,
        "contact_year": contact.year,
        "contact_month": contact.month,
        "contact_quarter": (contact.month - 1) // 3 + 1,
        "contact_dayofweek": contact.weekday(),
        "contact_weekend": int(contact.weekday() >= 5),
        "channel_name": payload.origin.replace("_", " ").title(),
        "has_declared_revenue": 0,
    }
    probability = score(features)
    now = utcnow()
    mql_id = f"MP-{datetime.now():%Y%m%d}-{uuid.uuid4().hex[:8].upper()}"
    with db() as conn:
        cur = conn.execute(
            "INSERT INTO leads(mql_id,display_name,email,phone,owner,origin,landing_page_id,channel_name,first_contact_date,status,conversion_score,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (mql_id, payload.name.strip(), payload.email or None, payload.phone or None, payload.owner or None, payload.origin, payload.landing_page_id or "unknown", features["channel_name"], contact.isoformat(), "new", probability, now, now),
        )
        conn.execute("INSERT INTO score_history(lead_id,score,event,created_at) VALUES(?,?,?,?)", (cur.lastrowid, probability * 100, "Lead created and scored", now))
        row = conn.execute("SELECT * FROM leads WHERE id=?", (cur.lastrowid,)).fetchone()
        return lead_dict(row, conn)


@app.get("/api/leads/{lead_id}")
def get_lead(lead_id: int):
    with db() as conn:
        row = conn.execute("SELECT * FROM leads WHERE id=?", (lead_id,)).fetchone()
        if not row: raise HTTPException(404, "Lead not found")
        result = lead_dict(row, conn)
        result["activities"] = [dict(x) for x in conn.execute("SELECT * FROM activities WHERE lead_id=? ORDER BY created_at DESC", (lead_id,))]
        return result


@app.patch("/api/leads/{lead_id}")
def update_lead(lead_id: int, payload: LeadPatch):
    changes = payload.model_dump(exclude_none=True)
    if not changes: raise HTTPException(400, "No changes supplied")
    changes["updated_at"] = utcnow()
    with db() as conn:
        if not conn.execute("SELECT 1 FROM leads WHERE id=?", (lead_id,)).fetchone(): raise HTTPException(404, "Lead not found")
        conn.execute(f"UPDATE leads SET {','.join(f'{k}=?' for k in changes)} WHERE id=?", (*changes.values(), lead_id))
    return get_lead(lead_id)


@app.post("/api/leads/{lead_id}/score")
def rescore(lead_id: int, payload: ScorePayload | None = None):
    with db() as conn:
        row = conn.execute("SELECT * FROM leads WHERE id=?", (lead_id,)).fetchone()
        if not row: raise HTTPException(404, "Lead not found")
        source = payload.model_dump() if payload else {"landing_page_id": row["landing_page_id"], "origin": row["origin"], "channel_name": row["channel_name"]}
        probability = score(source)
        now = utcnow()
        conn.execute("UPDATE leads SET conversion_score=?,updated_at=? WHERE id=?", (probability, now, lead_id))
        conn.execute("INSERT INTO score_history(lead_id,score,event,created_at) VALUES(?,?,?,?)", (lead_id, probability * 100, "Lead rescored after update", now))
    return {"lead_id": lead_id, "conversion_score": round(probability * 100, 2)}


@app.get("/api/leads/{lead_id}/score-history")
def score_history(lead_id: int):
    with db() as conn:
        if not conn.execute("SELECT 1 FROM leads WHERE id=?", (lead_id,)).fetchone(): raise HTTPException(404, "Lead not found")
        rows = [dict(r) for r in conn.execute("SELECT * FROM score_history WHERE lead_id=? ORDER BY created_at", (lead_id,))]
        prev = None
        for row in rows:
            row["change"] = None if prev is None else round(row["score"] - prev, 2); prev = row["score"]
        return {"items": rows}


@app.post("/api/leads/{lead_id}/activities", status_code=201)
def create_activity(lead_id: int, payload: ActivityPayload):
    now = utcnow()
    status_map = {"contacted": "contacted", "interested": "interested", "not_interested": "not_interested", "converted": "converted", "nurture": "nurture"}
    with db() as conn:
        if not conn.execute("SELECT 1 FROM leads WHERE id=?", (lead_id,)).fetchone(): raise HTTPException(404, "Lead not found")
        cur = conn.execute("INSERT INTO activities(lead_id,kind,note,created_at) VALUES(?,?,?,?)", (lead_id, payload.kind, payload.note, now))
        fields = {"updated_at": now}
        if payload.kind in ("call", "email", "contacted"): fields["last_contact_at"] = now
        if payload.kind in status_map: fields["status"] = status_map[payload.kind]
        conn.execute(f"UPDATE leads SET {','.join(f'{k}=?' for k in fields)} WHERE id=?", (*fields.values(), lead_id))
        return {"id": cur.lastrowid, "lead_id": lead_id, "kind": payload.kind, "note": payload.note, "created_at": now}


@app.post("/api/leads/{lead_id}/followups", status_code=201)
def create_followup(lead_id: int, payload: FollowupPayload):
    due = payload.due_at.astimezone(timezone.utc).isoformat()
    with db() as conn:
        if not conn.execute("SELECT 1 FROM leads WHERE id=?", (lead_id,)).fetchone(): raise HTTPException(404, "Lead not found")
        cur = conn.execute("INSERT INTO followups(lead_id,due_at,note,created_at) VALUES(?,?,?,?)", (lead_id, due, payload.note, utcnow()))
        conn.execute("UPDATE leads SET next_follow_up_at=?,updated_at=? WHERE id=?", (due, utcnow(), lead_id))
        return {"id": cur.lastrowid, "lead_id": lead_id, "due_at": due, "status": "open"}


@app.get("/api/work-queue")
def work_queue(limit: int = Query(40, le=100)):
    with db() as conn:
        rows = conn.execute("SELECT * FROM leads WHERE status NOT IN ('converted','not_interested') ORDER BY updated_at DESC LIMIT 500").fetchall()
        items = sorted((lead_dict(r, conn) for r in rows), key=lambda x: x["priority_score"], reverse=True)[:limit]
        today = date.today().isoformat()
        all_rows = conn.execute("SELECT status,next_follow_up_at,updated_at FROM leads").fetchall()
        summary = {"high_priority": sum(x["priority"] == "high" for x in items), "due_today": sum(bool(r["next_follow_up_at"] and r["next_follow_up_at"][:10] == today) for r in all_rows), "overdue": sum(bool(r["next_follow_up_at"] and r["next_follow_up_at"][:10] < today and r["status"] not in ('converted','not_interested')) for r in all_rows), "completed_today": sum(r["status"] in ('converted','not_interested') and r["updated_at"][:10] == today for r in all_rows)}
        return {"summary": summary, "items": items, "weights": PRIORITY_WEIGHTS}


def validate_import(content: bytes) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    if len(content) > 5 * 1024 * 1024: raise HTTPException(413, "CSV file exceeds the 5 MB limit")
    try: text = content.decode("utf-8-sig")
    except UnicodeDecodeError: raise HTTPException(400, "CSV must use UTF-8 encoding")
    reader = csv.DictReader(io.StringIO(text))
    if not reader.fieldnames: raise HTTPException(400, "CSV header is missing")
    allowed = {"lead_id", "name", "email", "phone", "origin", "landing_page_id", "first_contact_date"}
    unknown = set(reader.fieldnames) - allowed
    if unknown: raise HTTPException(400, f"Unsupported columns: {', '.join(sorted(unknown))}")
    valid, errors = [], []
    for number, row in enumerate(reader, 2):
        reasons = []
        if not row.get("lead_id"): reasons.append("lead_id is required")
        if not row.get("origin"): reasons.append("origin is required")
        if row.get("email") and "@" not in row["email"]: reasons.append("email is invalid")
        if reasons: errors.append({"row": number, "lead_id": row.get("lead_id"), "errors": reasons})
        else: valid.append(row)
    return valid, errors


def analyse_marketing_dataset(content: bytes, filename: str) -> dict[str, Any] | None:
    """Score an Olist analytical/raw MQL export without persisting historical rows.

    Outcome and post-close columns may be present in the CSV for evaluation, but
    only the nine prediction-time fields are passed to the model pipeline.
    """
    if len(content) > 5 * 1024 * 1024:
        raise HTTPException(413, "CSV file exceeds the 5 MB limit")
    try:
        frame = pd.read_csv(io.BytesIO(content))
    except (UnicodeDecodeError, pd.errors.ParserError):
        raise HTTPException(400, "CSV could not be read. Use a valid UTF-8 CSV file.")
    if "mql_id" not in frame.columns or "origin" not in frame.columns:
        return None
    if frame.empty:
        raise HTTPException(400, "CSV contains no lead rows")

    contact = pd.to_datetime(frame.get("first_contact_date"), errors="coerce")
    if contact.isna().all():
        contact = pd.Series(pd.Timestamp.now(), index=frame.index)
    landing = frame["landing_page_id"] if "landing_page_id" in frame else pd.Series("unknown", index=frame.index)
    origin = frame["origin"].fillna("unknown").astype(str)
    model_frame = pd.DataFrame({
        "landing_page_id": landing.fillna("unknown").astype(str),
        "origin": origin,
        "contact_year": frame["contact_year"] if "contact_year" in frame else contact.dt.year,
        "contact_month": frame["contact_month"] if "contact_month" in frame else contact.dt.month,
        "contact_quarter": frame["contact_quarter"] if "contact_quarter" in frame else contact.dt.quarter,
        "contact_dayofweek": frame["contact_dayofweek"] if "contact_dayofweek" in frame else contact.dt.dayofweek,
        "contact_weekend": frame["contact_weekend"] if "contact_weekend" in frame else contact.dt.dayofweek.isin([5, 6]).astype(int),
        "channel_name": frame["channel_name"] if "channel_name" in frame else origin.str.replace("_", " ").str.title(),
        "has_declared_revenue": frame["has_declared_revenue"] if "has_declared_revenue" in frame else 0,
    })
    for column in FEATURES:
        model_frame[column] = model_frame[column].fillna("unknown").astype(str)
    pipeline, _, _ = artifacts()
    probabilities = pipeline.predict_proba(model_frame[FEATURES])[:, 1] * 100
    routes = pd.Series(probabilities).map(lambda value: "high" if value >= 30 else "medium" if value >= 12 else "nurture")
    actual_rate = None
    closed_won = None
    if "is_converted" in frame:
        actual = pd.to_numeric(frame["is_converted"], errors="coerce").fillna(0).astype(int)
        closed_won = int(actual.sum())
        actual_rate = round(float(actual.mean() * 100), 2)
    items = []
    for index in range(min(len(frame), 200)):
        items.append({
            "lead_id": str(frame.iloc[index]["mql_id"]),
            "name": f"Lead {index + 1:04d}",
            "origin": origin.iloc[index],
            "conversion_score": round(float(probabilities[index]), 2),
            "route": routes.iloc[index],
        })
    return {
        "filename": filename,
        "dataset_mode": "historical_marketing_analysis",
        "message": "Marketing dataset validated. Leakage fields were ignored during scoring and historical rows were not duplicated in the CRM.",
        "total": len(frame),
        "accepted": len(frame),
        "rejected": 0,
        "closed_won": closed_won,
        "actual_conversion_rate": actual_rate,
        "average_predicted_conversion": round(float(probabilities.mean()), 2),
        "high_priority": int((routes == "high").sum()),
        "medium_priority": int((routes == "medium").sum()),
        "nurture": int((routes == "nurture").sum()),
        "items": items,
        "displayed": len(items),
        "errors": [],
    }


@app.post("/api/leads/import")
async def import_leads(file: UploadFile = File(...), save: bool = True):
    filename = Path(file.filename or "upload.csv").name
    if Path(filename).suffix.lower() != ".csv": raise HTTPException(400, "Only CSV files are accepted")
    content = await file.read()
    marketing_analysis = analyse_marketing_dataset(content, filename)
    if marketing_analysis is not None:
        return marketing_analysis
    valid, errors = validate_import(content)
    results = []
    now = utcnow()
    with db() as conn:
        for row in valid:
            contact = pd.to_datetime(row.get("first_contact_date") or datetime.now()).to_pydatetime()
            features = {"landing_page_id": row.get("landing_page_id") or "unknown", "origin": row["origin"], "contact_year": contact.year, "contact_month": contact.month, "contact_dayofweek": contact.weekday()}
            probability = score(features)
            conv = probability * 100
            route = "high" if conv >= 30 else "medium" if conv >= 12 else "nurture"
            item = {**row, "conversion_score": round(conv, 2), "route": route}
            if save:
                try:
                    cur = conn.execute("INSERT INTO leads(mql_id,display_name,email,phone,origin,landing_page_id,channel_name,first_contact_date,status,conversion_score,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)", (row["lead_id"], row.get("name") or row["lead_id"], row.get("email") or None, row.get("phone") or None, row["origin"], row.get("landing_page_id") or "unknown", row["origin"].replace("_", " ").title(), contact.date().isoformat(), "nurture" if route == "nurture" else "new", probability, now, now))
                    conn.execute("INSERT INTO score_history(lead_id,score,event,created_at) VALUES(?,?,?,?)", (cur.lastrowid, conv, "Lead imported and scored", now)); item["id"] = cur.lastrowid
                except sqlite3.IntegrityError:
                    errors.append({"row": None, "lead_id": row["lead_id"], "errors": ["lead_id already exists"]}); continue
            results.append(item)
        conn.execute("INSERT INTO imports(filename,total,accepted,rejected,created_at) VALUES(?,?,?,?,?)", (filename, len(valid)+len(errors), len(results), len(errors), now))
    return {"filename": filename, "total": len(valid)+len(errors), "accepted": len(results), "rejected": len(errors), "high_priority": sum(x["route"] == "high" for x in results), "medium_priority": sum(x["route"] == "medium" for x in results), "nurture": sum(x["route"] == "nurture" for x in results), "items": results, "errors": errors}


@app.get("/api/marketing-feedback")
def marketing_feedback():
    with db() as conn:
        rows = conn.execute("SELECT * FROM leads WHERE known_outcome IS NULL GROUP BY id").fetchall()
        grouped: dict[str, list[sqlite3.Row]] = {}
        for row in rows: grouped.setdefault(row["origin"], []).append(row)
        items = []
        for source, leads in grouped.items():
            ids = [x["id"] for x in leads]
            contacted = sum(bool(x["last_contact_at"]) for x in leads)
            interested = sum(x["status"] in ("interested", "converted") for x in leads)
            converted = sum(x["status"] == "converted" for x in leads)
            items.append({"source": source, "imported": len(leads), "average_predicted_conversion": round(sum(x["conversion_score"] for x in leads)/len(leads)*100, 1), "high_priority_pct": round(sum(operational_values(x, conn)["priority"] == "high" for x in leads)/len(leads)*100, 1), "contacted_pct": round(contacted/len(leads)*100, 1), "interested_pct": round(interested/len(leads)*100, 1), "actual_conversion_pct": round(converted/len(leads)*100, 1)})
        return {"items": items, "scope": "Operational CRM outcomes; historical Olist outcomes are excluded from this feedback loop."}


@app.get("/api/marketing-pulse")
def marketing_pulse():
    frame = pd.read_csv(DATASET)
    frame["origin"] = frame["origin"].fillna("unknown")
    source_rows = []
    for source, group in frame.groupby("origin"):
        won = int(group["is_converted"].sum())
        source_rows.append({
            "source": source,
            "channel_type": "paid" if source in {"paid_search", "social", "display"} else "owned_or_organic",
            "leads": len(group),
            "closed_won": won,
            "conversion_rate": round(won / len(group) * 100, 2),
            "share_of_leads": round(len(group) / len(frame) * 100, 2),
        })
    source_rows.sort(key=lambda row: row["conversion_rate"], reverse=True)
    contact_dates = pd.to_datetime(frame["first_contact_date"])
    dated = frame.assign(
        month=contact_dates.dt.to_period("M").astype(str),
        month_number=contact_dates.dt.month,
        day_number=contact_dates.dt.dayofweek,
    )
    trend = []
    for month, group in dated.groupby("month"):
        trend.append({"month": month, "leads": len(group), "conversion_rate": round(float(group["is_converted"].mean() * 100), 2)})
    scalable = [row for row in source_rows if row["source"] != "unknown" and row["leads"] >= 100]
    best = max(scalable, key=lambda row: row["conversion_rate"]) if scalable else source_rows[0]
    month_rows = [{
        "number": int(number),
        "label": datetime(2000, int(number), 1).strftime("%B"),
        "leads": len(group),
        "conversion_rate": round(float(group["is_converted"].mean() * 100), 2),
    } for number, group in dated.groupby("month_number")]
    day_labels = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    day_rows = [{
        "number": int(number),
        "label": day_labels[int(number)],
        "leads": len(group),
        "conversion_rate": round(float(group["is_converted"].mean() * 100), 2),
    } for number, group in dated.groupby("day_number")]
    best_month = max(month_rows, key=lambda row: row["conversion_rate"])
    best_day = max(day_rows, key=lambda row: row["conversion_rate"])
    _, metrics, _ = artifacts()
    return {
        "product": "Marketing Funnel",
        "total_mqls": len(frame),
        "closed_won": int(frame["is_converted"].sum()),
        "conversion_rate": round(float(frame["is_converted"].mean() * 100), 2),
        "not_converted": int((frame["is_converted"] == 0).sum()),
        "best_scalable_source": best,
        "source_performance": source_rows,
        "monthly_trend": trend,
        "timing": {"best_month": best_month, "best_day": best_day, "by_month": month_rows, "by_day": day_rows},
        "model_roc_auc": round(float(metrics["test_metrics"]["roc_auc"]), 3),
        "recommendation": f"Prioritize {best['source'].replace('_', ' ').title()} campaigns: {best['conversion_rate']}% historical conversion across {best['leads']:,} MQLs.",
        "definition": "Conversion rate = Closed Won sellers / Marketing Qualified Leads x 100.",
    }


@app.post("/api/marketing/predict")
def predict_campaign(payload: CampaignPrediction):
    campaign_date = payload.campaign_date
    probability = score({
        "landing_page_id": payload.landing_page_id,
        "origin": payload.origin,
        "contact_year": campaign_date.year,
        "contact_month": campaign_date.month,
        "contact_quarter": (campaign_date.month - 1) // 3 + 1,
        "contact_dayofweek": campaign_date.weekday(),
        "contact_weekend": int(campaign_date.weekday() >= 5),
        "channel_name": payload.origin.replace("_", " ").title(),
        "has_declared_revenue": 0,
    })
    conversion_rate = probability * 100
    return {
        "origin": payload.origin,
        "campaign_date": campaign_date.isoformat(),
        "planned_leads": payload.planned_leads,
        "predicted_conversion_rate": round(conversion_rate, 2),
        "expected_conversions": round(probability * payload.planned_leads, 1),
        "route": "high" if conversion_rate >= 30 else "medium" if conversion_rate >= 12 else "nurture",
        "model_used": "Olist Marketing Funnel Conversion Predictor",
        "note": "This is a model probability, not an actual historical outcome.",
    }


@app.get("/api/model/info")
def model_info():
    _, metrics, card = artifacts()
    return {"model_card": card, "metrics": metrics, "feature_contract": {"allowed": FEATURES, "excluded_leakage": LEAKAGE_FIELDS, "identifier": "mql_id", "encoder": "TargetEncoder fitted inside the training pipeline"}, "artifact": "06_machine_learning/artifacts/conversion_pipeline.joblib"}


@app.get("/api/data-quality")
def data_quality():
    leads = pd.read_csv(RAW_LEADS, parse_dates=["first_contact_date"])
    deals = pd.read_csv(RAW_DEALS, parse_dates=["won_date"])
    cycles = leads[["mql_id", "first_contact_date"]].merge(deals[["mql_id", "won_date"]], on="mql_id")
    delta = (cycles["won_date"] - cycles["first_contact_date"]).dt.days
    processed = pd.read_csv(DATASET)
    return {"mqls": len(leads), "closed_won": len(deals), "conversion_rate": round(len(deals)/len(leads)*100, 3), "raw_valid_sales_cycles": int((delta >= 0).sum()), "raw_negative_cycle_records": int((delta < 0).sum()), "processed_nonnegative_cycles": int((processed.time_to_close_days >= 0).sum()), "processing_note": "Phase 03 clipped the single negative raw cycle to zero; the raw anomaly remains documented.", "limitations": ["Declared monthly revenue is unsuitable for ROI analysis because 99.4% of unified values are zero or missing.", "Closed-deal fields are unavailable for non-converted leads and are excluded from prediction.", "Landing-page IDs are opaque and have no human-readable lookup.", "High-missingness post-close attributes must not drive acquisition decisions."]}


# Committee/demo mode: one local process serves both the React production build
# and every API route. The API routes above take precedence over this mount.
FRONTEND_DIST = DEPLOYMENT / "frontend" / "dist"
if FRONTEND_DIST.exists():
    app.mount("/", StaticFiles(directory=FRONTEND_DIST, html=True), name="marketing-funnel-ui")

# Marketing Funnel

Marketing Funnel is a committee-ready Marketing and Sales CRM workspace for the Olist acquisition funnel. It presents the verified 10.53% lead-to-won conversion rate, analyzes advertising channels and timing, simulates campaign conversion through the deployed model, scores new leads, and manages the sales handoff through Closed Won.

## Architecture

- **Frontend:** React, Vite, TypeScript, Lucide icons, Recharts, responsive CRM-style CSS.
- **Backend:** FastAPI, Pydantic validation, pandas/scikit-learn inference, SQLite.
- **ML:** the existing `06_machine_learning/artifacts/conversion_pipeline.joblib` is loaded once and never retrained by the app.
- **Historical source:** the prepared unified MQL dataset is read for first-run seeding. The app never overwrites it.
- **Operational state:** new contacts, owners, activities, follow-ups, score history, and imports live only in `backend/data/copilot.db`.

## Product features

- **My Work:** priority queue, daily counters, selected-lead workspace, deterministic next best action.
- **Leads:** CRM table, global search, filters, score/priority/status badges, lead detail modal.
- **Score History:** right-side drawer with a trend chart and immutable score-event table.
- **Import & Route:** UTF-8 CSV validation, rejected-row reporting, real batch predictions, and High/Medium/Nurture routing.
- **Marketing Funnel page:** verified MQL, Closed Won, channel/ads performance, timing, campaign prediction, lead creation, and CSV analysis.
- **Sales CRM page:** searchable pipeline, model score and priority, owner and status management, direct contact actions, interaction logging, and follow-up scheduling.
- **Model Intelligence:** real model card, metrics, allowed features, and excluded leakage contract.
- **Data Quality:** reconciles the 8,000/842 baseline and preserves the raw negative-cycle anomaly in governance notes.

## ML and CRM data separation

The model accepts exactly these nine prediction-time fields:

`landing_page_id`, `origin`, `contact_year`, `contact_month`, `contact_quarter`, `contact_dayofweek`, `contact_weekend`, `channel_name`, `has_declared_revenue`.

`mql_id` is an identifier. Outcome/post-close fields such as `seller_id`, `won_date`, `time_to_close_days`, sales-rep IDs, business segmentation, lead behavior and declared monthly revenue are blocked from score payloads. CRM fields such as email, phone, owner, notes, engagement and follow-up time never enter the ML model.

Score definitions:

- **Conversion Score:** model probability of becoming Closed Won.
- **Engagement Score:** points from CRM actions recorded after the lead enters this app; zero when there is no activity.
- **Operational Priority Score:** `0.60 × conversion + 0.25 × urgency + 0.15 × engagement`. It is a configurable heuristic, not a trained metric.

## Local setup — Windows PowerShell

From the repository root:

```powershell
Set-Location .\domains\olist_marketing_funnel\08_deployment
python -m pip install -r .\backend\requirements.txt
Set-Location .\frontend
npm.cmd install
Set-Location ..
```

Start both processes with:

```powershell
powershell -ExecutionPolicy Bypass -File .\start_app.ps1
```

Then open:

- App: `http://127.0.0.1:8000`
- OpenAPI: `http://127.0.0.1:8000/docs`
- Health: `http://127.0.0.1:8000/api/health`

Manual process commands, if preferred:

```powershell
Set-Location .\backend
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

```powershell
Set-Location .\frontend
npm.cmd run dev -- --host 127.0.0.1
```

## Testing

```powershell
Set-Location .\backend
$env:PYTHONPATH = "."
python -m pytest -q
Set-Location ..\frontend
npm.cmd run build
```

## CSV import schema

CSV files must be UTF-8, use a `.csv` extension, and be no larger than 5 MB.

| Field | Required | Purpose |
|---|---:|---|
| `lead_id` | Yes | Unique operational lead ID |
| `origin` | Yes | Prediction-time acquisition origin |
| `name` | No | Display name supplied by the importer |
| `email` | No | Operational contact data |
| `phone` | No | Operational contact data |
| `landing_page_id` | No | Prediction-time landing-page ID |
| `first_contact_date` | No | Derives allowed calendar features |

Unknown columns and malformed emails are returned as validation errors. No invalid row is silently discarded.

## Folder structure

```text
08_deployment/
├── backend/
│   ├── app/main.py
│   ├── data/.gitignore
│   ├── tests/test_api.py
│   └── requirements.txt
├── frontend/
│   ├── src/App.tsx
│   ├── src/styles.css
│   ├── package.json
│   └── vite.config.ts
├── .env.example
├── render.yaml
├── start_app.ps1
└── README.md
```

## Known limitations

- Authentication, real calling/email delivery, and external CRM synchronization are outside this local MVP.
- SQLite is suitable for local/single-node use. Render needs persistent disk or a managed database for durable operational state.
- Historical Olist rows have generated labels such as `Lead 0001`; no personal identities were fabricated.
- Historical records receive one genuine initial score event. No artificial score trend is generated.
- The model operating threshold uses illustrative value assumptions documented in Phase 06 and should be revalidated with Finance.
- The production bundle currently reports a non-blocking size warning; route-level code splitting is a future optimization.

## Screenshots

The screenshots below record the local application interface. They demonstrate the product workflow, not a publicly hosted production deployment.

### Marketing Funnel dashboard

![Marketing Funnel dashboard](Image/1.png)

This screen summarises the verified historical funnel in one place: marketing-qualified leads, closed-won sellers, the observed conversion rate, conversion by acquisition channel, and the time pattern of conversion. A marketing user can use it to identify where performance differs and decide what to investigate next. The ROC-AUC card is a model-quality summary; it is not a guarantee that a particular lead will convert.

### Campaign conversion simulator and CSV intake

![Campaign conversion simulator and CSV intake](Image/2.png)

This screen supports two controlled routes. The upper form lets a user select a channel, campaign date, landing page, and planned lead volume before asking the model for a campaign prediction. The lower area accepts a CSV file for validation and analysis. The separation makes clear whether a user is planning a new campaign or submitting data for analysis.

### Sales CRM handoff workspace

![Sales CRM handoff workspace](Image/3.png)

This screen is the operational handoff from marketing to sales. It lists leads with their source channel, model score, priority, engagement, pipeline status, owner, and next action. The list helps a salesperson decide which lead to review and contact first; it does not replace human judgement or automatically decide a lead's outcome.

## Deployment notes

`render.yaml` and `frontend/vercel.json` are non-destructive starting points. For Vercel, set `VITE_API_URL` to the deployed API origin before building. For a real hosted backend, configure persistent operational storage and restrict CORS to the final frontend domain.

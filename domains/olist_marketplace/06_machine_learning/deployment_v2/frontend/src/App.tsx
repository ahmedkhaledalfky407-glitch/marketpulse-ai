import { useEffect, useState } from "react";
import {
  health,
  metrics,
  modelInfo,
  predict,
  PredictRequest,
  PredictResponse,
} from "./api";

const FIELDS: { key: keyof PredictRequest; label: string; step: number }[] = [
  { key: "n_orders", label: "Number of past orders", step: 1 },
  { key: "total_spend", label: "Total amount spent (R$)", step: 10 },
  { key: "avg_order_value", label: "Average order value (R$)", step: 10 },
  { key: "total_freight", label: "Total freight paid (R$)", step: 5 },
  { key: "avg_review", label: "Average review score (1-5)", step: 0.1 },
  { key: "n_reviews", label: "Number of reviews given", step: 1 },
  { key: "n_products", label: "Distinct products purchased", step: 1 },
  { key: "n_sellers", label: "Distinct sellers used", step: 1 },
  { key: "n_categories", label: "Product categories browsed", step: 1 },
  { key: "n_payments", label: "Payment methods used", step: 1 },
  { key: "avg_payment_value", label: "Average payment value (R$)", step: 10 },
  { key: "late_delivery_rate", label: "Late-delivery rate (0-1)", step: 0.05 },
];

const DEFAULTS: PredictRequest = {
  n_orders: 2, total_spend: 500, avg_order_value: 250, total_freight: 50,
  avg_review: 4, n_reviews: 2, n_products: 5, n_sellers: 3, n_categories: 4,
  n_payments: 1, avg_payment_value: 250, late_delivery_rate: 0.1,
};

type Tab = "predict" | "dashboard" | "insights" | "about";

/** Segmented risk gauge shared with the V1 Streamlit demo: tier bands,
 *  operating-threshold tick and a marker at the predicted probability. */
function RiskGauge({ probability, threshold }: { probability: number; threshold: number }) {
  const pct = Math.min(Math.max(probability, 0), 1) * 100;
  const thr = Math.min(Math.max(threshold, 0), 1) * 100;
  return (
    <div className="gauge">
      <div className="gauge-track">
        <div className="gauge-seg seg-low" />
        <div className="gauge-seg seg-med" />
        <div className="gauge-seg seg-high" />
        <div className="gauge-threshold" style={{ left: `${thr}%` }} />
        <div className="gauge-marker" style={{ left: `${pct}%` }} />
      </div>
      <div className="gauge-scale">
        <span style={{ left: "0%" }}>0%</span>
        <span style={{ left: "30%" }}>30%</span>
        <span style={{ left: `${thr}%` }}>threshold {threshold.toFixed(2)}</span>
        <span style={{ left: "100%" }}>100%</span>
      </div>
    </div>
  );
}

/** Diverging SHAP bars around a centre zero line (red = toward churn). */
function Drivers({ drivers }: { drivers: Record<string, number> }) {
  const max = Math.max(...Object.values(drivers).map(Math.abs), 0.0001);
  return (
    <div className="drivers">
      {Object.entries(drivers).map(([name, v]) => (
        <div className="driver-row" key={name}>
          <span className="driver-name">{name}</span>
          <div className="driver-track">
            <div className="driver-zero" />
            <div
              className={`driver-fill ${v >= 0 ? "pos" : "neg"}`}
              style={{ width: `${(Math.abs(v) / max) * 50}%` }}
            />
          </div>
          <span className="driver-value">{v >= 0 ? "+" : ""}{v.toFixed(3)}</span>
        </div>
      ))}
      <p className="drivers-note">
        SHAP impact on churn risk — red increases risk, green decreases it.
      </p>
    </div>
  );
}

export default function App() {
  const [tab, setTab] = useState<Tab>("predict");
  const [form, setForm] = useState<PredictRequest>(DEFAULTS);
  const [result, setResult] = useState<PredictResponse | null>(null);
  const [error, setError] = useState<string>("");
  const [portfolio, setPortfolio] = useState<PredictResponse[]>([]);
  const [info, setInfo] = useState<any>(null);
  const [mets, setMets] = useState<any>(null);
  const [apiOk, setApiOk] = useState<boolean | null>(null);

  useEffect(() => {
    health().then(() => setApiOk(true)).catch(() => setApiOk(false));
    modelInfo().then(setInfo).catch(() => {});
    metrics().then(setMets).catch(() => {});
  }, []);

  async function onPredict() {
    setError("");
    try {
      const r = await predict(form);
      setResult(r);
      setPortfolio((p) => [...p, r]);
    } catch (e: any) {
      setError(`Prediction failed: ${e.message}. Is the backend running on :8000?`);
    }
  }

  const counts = {
    total: portfolio.length,
    high: portfolio.filter((p) => p.tier === "High").length,
    med: portfolio.filter((p) => p.tier === "Medium").length,
    low: portfolio.filter((p) => p.tier === "Low").length,
  };
  const avgProb = counts.total
    ? portfolio.reduce((s, p) => s + p.probability, 0) / counts.total
    : 0;

  return (
    <div className="shell">
      <header className="topbar">
        <div className="topbar-inner">
          <div>
            <h1>Olist Churn Predictor</h1>
            <p>Customer churn risk assessment · React + FastAPI (V2)</p>
          </div>
          <span className={`status-pill ${apiOk === null ? "" : apiOk ? "on" : "off"}`}>
            <span className="status-dot" />
            API {apiOk === null ? "checking…" : apiOk ? "online" : "offline"}
          </span>
        </div>
      </header>
      <nav className="tabs">
        <button className={tab === "predict" ? "active" : ""} onClick={() => setTab("predict")}>Churn Prediction</button>
        <button className={tab === "dashboard" ? "active" : ""} onClick={() => setTab("dashboard")}>Business Dashboard</button>
        <button className={tab === "insights" ? "active" : ""} onClick={() => setTab("insights")}>Model Insights</button>
        <button className={tab === "about" ? "active" : ""} onClick={() => setTab("about")}>About</button>
      </nav>
      <main>
        {tab === "predict" && (
          <div className="predict-layout">
            <div className="card">
              <h3>Customer profile</h3>
              <div className="grid">
                {FIELDS.map((f) => (
                  <label key={f.key}>
                    {f.label}
                    <input
                      type="number"
                      step={f.step}
                      value={form[f.key]}
                      onChange={(e) =>
                        setForm({ ...form, [f.key]: Number(e.target.value) })
                      }
                    />
                  </label>
                ))}
              </div>
              <button className="primary" onClick={onPredict}>
                Assess churn risk
              </button>
              {error && <p className="error">{error}</p>}
            </div>
            {result ? (
              <div className="card result-card">
                <div className="result-top">
                  <div>
                    <div className="result-label">Churn probability</div>
                    <div className="result-value">
                      {(result.probability * 100).toFixed(1)}%
                    </div>
                  </div>
                  <span className={`tier-badge tier-${result.tier}`}>
                    {result.tier_label}
                  </span>
                </div>
                <RiskGauge probability={result.probability} threshold={result.threshold} />
                <div className="recommendation">
                  <strong>Recommended action:</strong> {result.recommendation.action}
                  <br />
                  <strong>Owner:</strong> {result.recommendation.owner} ·{" "}
                  <strong>Priority:</strong> {result.recommendation.priority}
                </div>
                <h4>Top risk drivers (SHAP)</h4>
                <Drivers drivers={result.top_drivers} />
              </div>
            ) : (
              <div className="card placeholder">
                <h3>No assessment yet</h3>
                <p>
                  Fill in the customer profile and choose “Assess churn risk” to
                  see the probability, risk tier and the SHAP drivers behind it.
                </p>
              </div>
            )}
          </div>
        )}

        {tab === "dashboard" && (
          <div className="card">
            <h3>Session risk portfolio</h3>
            {portfolio.length === 0 ? (
              <p>No predictions yet in this session — run an assessment first.</p>
            ) : (
              <>
                <div className="stat-grid">
                  <div className="stat"><span>Assessed</span><strong>{counts.total}</strong></div>
                  <div className="stat danger"><span>High risk</span><strong>{counts.high}</strong></div>
                  <div className="stat accent"><span>Medium risk</span><strong>{counts.med}</strong></div>
                  <div className="stat success"><span>Low risk</span><strong>{counts.low}</strong></div>
                  <div className="stat"><span>Avg. probability</span><strong>{(avgProb * 100).toFixed(1)}%</strong></div>
                </div>
                <div className="mix-bar">
                  <div className="mix-seg low" style={{ width: `${(counts.low / counts.total) * 100}%` }} />
                  <div className="mix-seg med" style={{ width: `${(counts.med / counts.total) * 100}%` }} />
                  <div className="mix-seg high" style={{ width: `${(counts.high / counts.total) * 100}%` }} />
                </div>
                <table>
                  <thead>
                    <tr><th>#</th><th>Probability</th><th>Tier</th></tr>
                  </thead>
                  <tbody>
                    {portfolio.map((p, i) => (
                      <tr key={i}>
                        <td>{i + 1}</td>
                        <td>{(p.probability * 100).toFixed(1)}%</td>
                        <td><span className={`tier-badge small tier-${p.tier}`}>{p.tier_label}</span></td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </>
            )}
          </div>
        )}

        {tab === "insights" && (
          <div className="card">
            <h3>Model governance & metrics</h3>
            {info ? (
              <p>
                <strong>{info.model_card.model_name}</strong> · version{" "}
                {info.model_card.version} · owner {info.model_card.owner} ·{" "}
                {info.model_card.methodology}
                <br />
                Label: {info.model_card.label_definition}
                <br />
                Limitations: {info.model_card.limitations}
              </p>
            ) : (
              <p>Model info unavailable (backend offline).</p>
            )}
            {mets?.test_metrics && (
              <>
                <div className="metrics">
                  {Object.entries(mets.test_metrics).map(([k, v]) => (
                    <div className="metric-row" key={k}>
                      <span className="metric-name">{k}</span>
                      <div className="metric-track">
                        <div className="metric-fill" style={{ width: `${Number(v) * 100}%` }} />
                      </div>
                      <span className="metric-value">{Number(v).toFixed(4)}</span>
                    </div>
                  ))}
                </div>
                <table>
                  <tbody>
                    {Object.entries(mets.test_metrics).map(([k, v]) => (
                      <tr key={k}>
                        <td>{k}</td>
                        <td>{Number(v).toFixed(4)}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </>
            )}
          </div>
        )}

        {tab === "about" && (
          <div className="card prose">
            <h3>About this project</h3>
            <p>
              Deployment V2 re-platforms the V1 Streamlit demo into a React +
              FastAPI application. All ML logic lives in the backend; this
              frontend only renders API responses. The Phase 06 gradient
              boosting pipeline, its 12 leakage-controlled features, the 0.45
              profit-optimal threshold and SHAP explanations are reused.
              Dataset: Brazilian E-Commerce Public Dataset by Olist.
            </p>
          </div>
        )}
      </main>
      <footer>
        Olist Churn Predictor — Phase 06 churn model · Local demonstration
        only; not a production system.
      </footer>
    </div>
  );
}

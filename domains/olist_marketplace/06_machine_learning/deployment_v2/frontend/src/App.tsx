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

  const maxDriver = result
    ? Math.max(...Object.values(result.top_drivers).map(Math.abs), 0.0001)
    : 1;

  return (
    <div>
      <header className="topbar">
        <h1>Olist Churn Predictor — V2</h1>
        <p>
          Customer Churn Risk Assessment · React + FastAPI · API status:{" "}
          {apiOk === null ? "…" : apiOk ? "🟢 online" : "🔴 offline"}
        </p>
      </header>
      <nav className="tabs">
        <button className={tab === "predict" ? "active" : ""} onClick={() => setTab("predict")}>🛒 Churn Prediction</button>
        <button className={tab === "dashboard" ? "active" : ""} onClick={() => setTab("dashboard")}>📊 Business Dashboard</button>
        <button className={tab === "insights" ? "active" : ""} onClick={() => setTab("insights")}>🧠 Model Insights</button>
        <button className={tab === "about" ? "active" : ""} onClick={() => setTab("about")}>ℹ️ About</button>
      </nav>
      <main>
        {tab === "predict" && (
          <>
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
            {result && (
              <div className="card">
                <h3>
                  Churn probability: {(result.probability * 100).toFixed(1)}% —{" "}
                  <span className={`tier-${result.tier}`}>{result.tier_label}</span>
                </h3>
                <p>
                  <strong>Recommended action:</strong> {result.recommendation.action}
                  <br />
                  <strong>Owner:</strong> {result.recommendation.owner} ·{" "}
                  <strong>Priority:</strong> {result.recommendation.priority} ·{" "}
                  <strong>Threshold:</strong> {result.threshold.toFixed(2)}
                </p>
                <h4>Top risk drivers (SHAP)</h4>
                {Object.entries(result.top_drivers).map(([name, v]) => (
                  <div className="bar-row" key={name}>
                    <span className="name">{name}</span>
                    <div className="bar-track">
                      <div
                        className="bar-fill"
                        style={{
                          width: `${(Math.abs(v) / maxDriver) * 100}%`,
                          background: v >= 0 ? "#e74c3c" : "#2ecc71",
                        }}
                      />
                    </div>
                    <span>{v >= 0 ? "+" : ""}{v.toFixed(3)}</span>
                  </div>
                ))}
              </div>
            )}
          </>
        )}

        {tab === "dashboard" && (
          <div className="card">
            <h3>Session risk portfolio</h3>
            {portfolio.length === 0 ? (
              <p>No predictions yet in this session — run an assessment first.</p>
            ) : (
              <>
                <p>
                  Assessed: {portfolio.length} · High:{" "}
                  {portfolio.filter((p) => p.tier === "High").length} · Medium:{" "}
                  {portfolio.filter((p) => p.tier === "Medium").length} · Low:{" "}
                  {portfolio.filter((p) => p.tier === "Low").length}
                </p>
                <table>
                  <thead>
                    <tr><th>#</th><th>Probability</th><th>Tier</th></tr>
                  </thead>
                  <tbody>
                    {portfolio.map((p, i) => (
                      <tr key={i}>
                        <td>{i + 1}</td>
                        <td>{(p.probability * 100).toFixed(1)}%</td>
                        <td className={`tier-${p.tier}`}>{p.tier_label}</td>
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
            )}
          </div>
        )}

        {tab === "about" && (
          <div className="card">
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
    </div>
  );
}

// API client — the frontend never predicts; all ML logic is in the backend.
const BASE =
  (import.meta.env.VITE_API_BASE_URL as string | undefined) ??
  "http://localhost:8000";

export interface PredictRequest {
  n_orders: number;
  total_spend: number;
  avg_order_value: number;
  total_freight: number;
  avg_review: number;
  n_reviews: number;
  n_products: number;
  n_sellers: number;
  n_categories: number;
  n_payments: number;
  avg_payment_value: number;
  late_delivery_rate: number;
}

export interface PredictResponse {
  probability: number;
  tier: string;
  tier_label: string;
  threshold: number;
  recommendation: { action: string; owner: string; priority: string };
  top_drivers: Record<string, number>;
  base_value: number;
}

export async function predict(req: PredictRequest): Promise<PredictResponse> {
  const r = await fetch(`${BASE}/predict`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(req),
  });
  if (!r.ok) throw new Error(`API error ${r.status}`);
  return r.json();
}

export async function modelInfo(): Promise<any> {
  const r = await fetch(`${BASE}/model-info`);
  if (!r.ok) throw new Error(`API error ${r.status}`);
  return r.json();
}

export async function metrics(): Promise<any> {
  const r = await fetch(`${BASE}/metrics`);
  if (!r.ok) throw new Error(`API error ${r.status}`);
  return r.json();
}

export async function health(): Promise<any> {
  const r = await fetch(`${BASE}/health`);
  if (!r.ok) throw new Error(`API error ${r.status}`);
  return r.json();
}

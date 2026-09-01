param(
  [string]$ApiUrl = "http://127.0.0.1:8082",
  [string]$UiOrigin = "http://127.0.0.1:5174"
)

$ErrorActionPreference = "Stop"
$health = Invoke-RestMethod "$ApiUrl/health"
if ($health.status -ne "ok" -or -not $health.model_ready) { throw "API/model is not ready: $($health | ConvertTo-Json -Compress)" }

$preflight = Invoke-WebRequest "$ApiUrl/recommend" -Method Options -Headers @{
  Origin = $UiOrigin
  "Access-Control-Request-Method" = "POST"
  "Access-Control-Request-Headers" = "content-type"
} -UseBasicParsing
if ($preflight.Headers["access-control-allow-origin"] -ne $UiOrigin) { throw "CORS failed" }

$features = @{
  u_n_orders = 12; u_n_items = 80; u_reorder_rate = 0.59; u_n_unique_prods = 60; u_avg_basket = 8
  p_n_orders = 20000; p_n_users = 10000; p_reorder_rate = 0.65; p_n_items = 30000
  up_n_purchases = 5; up_n_reorders = 4; up_reorder_rate = 0.8; up_days_since = 7
  up_orders_since = 1; up_freq = 0.42; up_in_history = 1; als_score = 0.3; als_rank = 10; max_embed_sim = 1
}
$payload = @{
  customer_id = 35549; kind = "reorder"; limit = 3
  candidates = @(
    @{ product_id = 24852; product_name = "Banana"; features = $features }
    @{ product_id = 13176; product_name = "Bag of Organic Bananas"; features = $features }
    @{ product_id = 27845; product_name = "Organic Whole Milk"; features = $features }
  )
} | ConvertTo-Json -Depth 10

$result = Invoke-RestMethod "$ApiUrl/recommend" -Method Post -ContentType "application/json" -Body $payload
if ($result.recommendations.Count -ne 3) { throw "Recommendation response is incomplete" }
Write-Output "PASS: health/model/CORS/recommendation"
$result | ConvertTo-Json -Depth 10

$customers = Invoke-RestMethod "$ApiUrl/customers?limit=1"
$customerId = $customers.customers[0]
$real = Invoke-RestMethod "$ApiUrl/customers/$customerId/recommendations?kind=reorder&limit=5"
if ($real.customer_id -ne $customerId -or $real.recommendations.Count -lt 1) { throw "Prepared customer recommendation failed" }
Write-Output "PASS: prepared customer snapshot recommendation (customer $customerId)"

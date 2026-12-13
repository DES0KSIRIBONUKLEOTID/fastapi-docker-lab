# Lab 9 — capacity planning and cost estimate (Google Cloud)

`Lab9_Capacity_Cost_GCP.xlsx` contains the model used in the report:

| Sheet | Content |
|---|---|
| Припущення | Tariffs (us-central1, USD, checked 13.12.2026) and assumptions |
| Budget | Methodics structure A–Q: requests, peak RPS, replicas, Cloud Run charges |
| Kubernetes | GKE Standard zonal: pods per node, nodes (HA / N+1), node-hours, cost |
| HPA | `desiredReplicas = ceil(current × metric / target)` with min/max limits |
| TCO | Full monthly budget for Cloud Run and GKE, 20% reserve, cost per 1000 requests |
| Sensitivity | Latency, concurrency, traffic ×2, RAM, min instances |
| Калькулятор GCP | Values from Google Cloud Pricing Calculator |
| Графіки | Comparison charts |

Nothing was deployed; this is an estimate, not a bill.

Google Cloud Pricing Calculator estimates:
- Main project (Cloud Run, Cloud SQL, Cloud Storage, Artifact Registry, Cloud Logging):
  https://cloud.google.com/products/calculator/estimate-preview/CiQ3YTU5ZDI5My04NTQzLTRiZGMtODZiZi1mNDZhNzIzMDVhYTIQAQ%3D%3D
- GKE Standard (separate estimate):
  https://cloud.google.com/products/calculator/estimate-preview/CiRhMjBkYTgzYy1mZTY3LTQwNWYtOTBlOC1lMzJmY2FjNTVmNTgQAQ%3D%3D

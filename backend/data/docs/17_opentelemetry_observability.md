# OpenTelemetry — Distributed Tracing & Metrics

## Τα 3 Πυλώνια Παρατηρησιμότητας
1. **Traces & Spans:** Παρακολουθούν τη διαδρομή ενός αιτήματος σε πολλαπλά microservices μέσω `traceparent` header.
2. **Metrics:** Μετρητές latency (histograms), throughput και error rates.
3. **Logs:** Δομημένα JSON logs συσχετισμένα με `trace_id` και `span_id`.

## Auto-Instrumentation στην Python
Με την εντολή `opentelemetry-instrument uvicorn app:app` ενεργοποιείται αυτόματη καταγραφή για FastAPI, HTTPX, SQLAlchemy και Redis χωρίς αλλαγή του επιχειρησιακού κώδικα.

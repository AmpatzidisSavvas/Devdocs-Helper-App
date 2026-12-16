# Docker & Docker Compose — Multi-Stage Builds & Networking

## Multi-Stage Dockerfile για Python
Μειώνει το μέγεθος του image διαχωρίζοντας τα build tools από το τελικό runtime:

```dockerfile
FROM python:3.12-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip wheel --no-cache-dir --wheel-dir /wheels -r requirements.txt

FROM python:3.12-slim
WORKDIR /app
COPY --from=builder /wheels /wheels
RUN pip install --no-cache /wheels/*
COPY src/ ./src/
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## Εσωτερική Επικοινωνία Υπηρεσιών
Μέσα στο ίδιο `docker-compose.yml`, οι υπηρεσίες επικοινωνούν χρησιμοποιώντας το **όνομα της υπηρεσίας** ως hostname (π.χ. `redis://redis:6379` και όχι `localhost`).

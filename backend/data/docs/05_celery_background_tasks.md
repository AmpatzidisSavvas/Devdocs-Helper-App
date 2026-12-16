# Celery — Κατανεμημένες Εργασίες & Retries

## Αρχιτεκτονική & Broker
Το **Celery** εκτελεί ασύγχρονες εργασίες στο παρασκήνιο με message broker (Redis ή RabbitMQ).

## Αυτόματο Retry με Exponential Backoff
Για εργασίες που καλούν εξωτερικά APIs, χρησιμοποιούμε `autoretry_for` και `retry_backoff=True`:

```python
from celery import Celery
import httpx

celery_app = Celery("tasks", broker="redis://localhost:6379/1")

@celery_app.task(
    bind=True,
    autoretry_for=(httpx.RequestError,),
    retry_backoff=True,
    max_retries=4,
)
def sync_webhook(self, payload: dict):
    res = httpx.post("https://example.org/hook", json=payload, timeout=5.0)
    res.raise_for_status()
```

## Idempotency σε Workers
Επειδή ένα task μπορεί να εκτελεστεί πάνω από μία φορά (at-least-once delivery), αποθηκεύστε μοναδικό `task_id` ή `idempotency_key` στη βάση πριν τη χρέωση ή αποστολή email.

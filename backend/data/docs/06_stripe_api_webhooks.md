# Stripe API — PaymentIntents & Webhook Verification

## Δημιουργία PaymentIntent (Amounts σε cents)
Στο Stripe API όλα τα ποσά δηλώνονται στη μικρότερη νομισματική μονάδα (π.χ. `1999` = €19.99):

```python
import stripe

stripe.api_key = "sk-live-stripe9876543210abcdef"

intent = stripe.PaymentIntent.create(
    amount=1999,
    currency="eur",
    metadata={"order_id": "ORD-2026-041"},
)
```

## Επαλήθευση Υπογραφής Webhook
Ποτέ μην εμπιστεύεστε μη επαληθευμένα webhooks. Χρησιμοποιήστε το `stripe.Webhook.construct_event` με το raw body (`request.body()`) και το header `Stripe-Signature`:

```python
event = stripe.Webhook.construct_event(
    payload=raw_body,
    sig_header=stripe_signature,
    secret="whsec_live_1234567890abcdef",
)
```

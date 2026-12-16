# HTTPX — Σύγχρονος & Ασύγχρονος HTTP Client

## Περιγραφή
Η βιβλιοθήκη **HTTPX** παρέχει HTTP/1.1 και HTTP/2 client για Python με υποστήριξη `async/await` και συμβατότητα με το API του `requests`.

## Ρύθμιση Timeouts & Connection Limits
Στο `httpx.AsyncClient` μπορούμε να ορίσουμε ξεχωριστά όρια για σύνδεση (`connect`) και ανάγνωση (`read`), καθώς και όριο ταυτόχρονων συνδέσεων μέσω `httpx.Limits`:

```python
import httpx

timeout = httpx.Timeout(10.0, connect=3.0)
limits = httpx.Limits(max_keepalive_connections=10, max_connections=50)

async def fetch_data(url: str):
    async with httpx.AsyncClient(timeout=timeout, limits=limits) as client:
        response = await client.get(url)
        response.raise_for_status()
        return response.json()
```

## Σημαντικό για Διαχείριση Πόρων
Πάντα χρησιμοποιείτε `async with httpx.AsyncClient()` ή καλέστε `await client.aclose()` ώστε να μην μένουν ανοιχτά sockets.

# Redis (redis-py) — Caching & Rate Limiting

## Σύνδεση & TTL Caching
Η βιβλιοθήκη `redis.asyncio` επιτρέπει αποθήκευση κλειδιών με χρόνο λήξης (`ex` σε δευτερόλεπτα):

```python
import redis.asyncio as redis

r = redis.from_url("redis://localhost:6379/0", decode_responses=True)

async def cache_response(key: str, value: str):
    await r.set(key, value, ex=300)  # Λήξη σε 5 λεπτά
    return await r.get(key)
```

## Sliding Window / Fixed Window Rate Limiting
Με την ατομική εντολή `INCR` και `EXPIRE` υλοποιούμε rate limiter (π.χ. 100 αιτήματα ανά 60 δευτερόλεπτα ανά IP):

```python
async def is_rate_limited(ip: str, limit: int = 100) -> bool:
    key = f"rl:{ip}"
    count = await r.incr(key)
    if count == 1:
        await r.expire(key, 60)
    return count > limit
```

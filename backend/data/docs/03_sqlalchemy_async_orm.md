# SQLAlchemy 2.0 — Async ORM & Sessions

## Σύνδεση με Ασύγχρονη Βάση (`create_async_engine`)
Για ασύγχρονη επικοινωνία με PostgreSQL (`asyncpg`) ή SQLite (`aiosqlite`) χρησιμοποιούμε `create_async_engine` και `async_sessionmaker`:

```python
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy import select

engine = create_async_engine("postgresql+asyncpg://user:pass@localhost/appdb", echo=False)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)

async def get_user_by_email(email: str):
    async with AsyncSessionLocal() as session:
        result = await session.execute(select(User).where(User.email == email))
        return result.scalar_one_or_none()
```

## Προσοχή στο `expire_on_commit=False`
Σε ασύγχρονο κώδικα, το `expire_on_commit=False` αποτρέπει τα σφάλματα `MissingGreenlet` όταν προσπελαύνετε πεδία ενός model μετά το `await session.commit()`.

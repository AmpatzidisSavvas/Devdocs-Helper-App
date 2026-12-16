# Pydantic Settings — Διαχείριση Ρυθμίσεων & Μυστικών

## Ασφαλής Φόρτωση από `.env`
Η βιβλιοθήκη `pydantic-settings` επικυρώνει τους τύπους των μεταβλητών περιβάλλοντος κατά την εκκίνηση της εφαρμογής:

```python
from pydantic import SecretStr
from pydantic_settings import BaseSettings

class AppConfig(BaseSettings):
    database_url: str
    gemini_api_key: SecretStr
    debug: bool = False

    class Config:
        env_file = ".env"
```

## Προστασία από Διαρροή σε Logs
Ο τύπος `SecretStr` αποκρύπτει την πραγματική τιμή όταν εκτυπώνεται το αντικείμενο ρυθμίσεων (`SecretStr('**********')`), αποτρέποντας τυχαία καταγραφή κλειδιών στα logs.

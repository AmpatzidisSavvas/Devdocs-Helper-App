# FastAPI — Routing, Pydantic Validation & Dependencies

## Περιγραφή & Εγκατάσταση
Το **FastAPI** είναι σύγχρονο Python web framework για κατασκευή REST APIs βασισμένο σε type hints και Pydantic.
```bash
pip install "fastapi[standard]"
```

## Ορισμός Endpoint & Validation (Pydantic v2)
Για έλεγχο δεδομένων εισόδου χρησιμοποιούμε κλάσεις `BaseModel`. Σε περίπτωση σφάλματος validation, το FastAPI επιστρέφει αυτόματα κωδικό `422 Unprocessable Entity`.

```python
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class ItemIn(BaseModel):
    name: str = Field(..., min_length=2)
    price: float = Field(..., gt=0)

@app.post("/items", status_code=201)
def create_item(item: ItemIn):
    return {"created": item.name, "price": item.price}
```

## Dependency Injection (`Depends`)
Με το `Depends` μοιράζουμε λογική αυθεντικοποίησης ή database sessions ανά request. Το `yield` επιτρέπει αυτόματο καθαρισμό (cleanup) μετά την ολοκλήρωση της απόκρισης.

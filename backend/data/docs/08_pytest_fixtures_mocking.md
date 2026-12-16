# Pytest — Fixtures, Parametrize & Mocking

## Παραμετροποιημένες Δοκιμές (`@pytest.mark.parametrize`)
Επιτρέπει την εκτέλεση της ίδιας συνάρτησης ελέγχου με πολλαπλά σενάρια εισόδου/εξόδου:

```python
import pytest

@pytest.mark.parametrize("raw,expected", [
    ("  hello  ", "hello"),
    ("WORLD", "world"),
])
def test_normalize(raw, expected):
    assert raw.strip().lower() == expected
```

## Mocking Εξωτερικών Κλήσεων (`monkeypatch`)
Με το ενσωματωμένο fixture `monkeypatch` αντικαθιστούμε συναρτήσεις ή μεταβλητές περιβάλλοντος (`monkeypatch.setenv("API_KEY", "test")`) χωρίς πραγματικές κλήσεις δικτύου.

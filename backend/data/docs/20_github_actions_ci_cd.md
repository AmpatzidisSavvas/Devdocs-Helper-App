# GitHub Actions — CI Pipeline για Python & React

## Αυτοματοποιημένος Έλεγχος σε Κάθε Pull Request
Ένα τυπικό workflow (`.github/workflows/ci.yml`) εκτελεί linting (`ruff`), unit tests (`pytest`) και frontend build:

```yaml
name: CI
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -r requirements.txt
      - run: PYTHONPATH=src pytest -v
```

## Caching Εξαρτήσεων
Η ενεργοποίηση `cache: "pip"` ή `cache: "npm"` στα setup actions μειώνει τον χρόνο εκτέλεσης του CI κατά 40–60%.

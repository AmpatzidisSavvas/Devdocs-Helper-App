# Playwright (Python) — E2E Testing & Scraping

## Auto-Waiting & Locators
Το **Playwright** περιμένει αυτόματα να γίνει ορατό και clickable ένα στοιχείο πριν αλληλεπιδράσει μαζί του, μειώνοντας τα flaky tests:

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("https://example.com/login")
    page.get_by_label("Email").fill("dev@example.com")
    page.get_by_role("button", name="Sign in").click()
    browser.close()
```

## Βέλτιστη Πρακτική Selectors
Προτιμάτε user-facing locators (`get_by_role`, `get_by_label`, `get_by_text`) αντί για εύθραυστα CSS selectors ή XPath.

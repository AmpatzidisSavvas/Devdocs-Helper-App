# JWT & OAuth2 — Access vs Refresh Tokens

## Ροή Tokens & Χρόνοι Ζωής
- **Access Token (JWT):** Μικρής διάρκειας (**15–30 λεπτά**), αποστέλλεται σε κάθε API κλήση στο header `Authorization: Bearer <token>`. Περιέχει claims όπως `sub`, `exp`, `scope`.
- **Refresh Token:** Μεγαλύτερης διάρκειας (**7–30 ημέρες**), αποθηκεύεται σε `HttpOnly; Secure; SameSite=Strict` cookie και χρησιμοποιείται αποκλειστικά στο endpoint `POST /auth/refresh` για έκδοση νέου Access Token.

## Αποφυγή Ευπαθειών JWT
Πάντα ορίζετε ρητά τους επιτρεπόμενους αλγορίθμους επαλήθευσης (π.χ. `algorithms=["RS256"]` ή `["HS256"]`) ώστε να αποτραπεί επίθεση `alg: none`.

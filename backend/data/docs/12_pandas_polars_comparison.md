# Σύγκριση Βιβλιοθηκών Δεδομένων: Pandas vs Polars

## Βασικές Διαφορές Αρχιτεκτονικής
- **Pandas:** Single-threaded εκτέλεση στη μνήμη, βασισμένη σε NumPy, ιδανική για μικρά/μεσαία datasets (< 500 MB) και πλούσιο οικοσύστημα συμβατότητας.
- **Polars:** Γραμμένη σε Rust, πολυνηματική (multi-threaded) με Apache Arrow μνήμη και **Lazy Evaluation** (`scan_parquet`, `.filter()`, `.collect()`), βελτιστοποιώντας το query plan πριν την εκτέλεση.

## Πότε προτιμάται η καθεμία
Χρησιμοποιήστε **Pandas** για γρήγορο exploratory analysis και συμβατότητα με παλαιότερες βιβλιοθήκες ML. Χρησιμοποιήστε **Polars** για βαριά ETL pipelines, μεγάλα αρχεία Parquet/CSV και χαμηλή κατανάλωση RAM.

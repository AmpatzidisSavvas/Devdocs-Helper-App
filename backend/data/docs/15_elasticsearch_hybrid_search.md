# Elasticsearch — BM25 Lexical Search & kNN Vector Search

## Hybrid Search (BM25 + Dense Vectors)
Η υβριδική αναζήτηση συνδυάζει ακριβές ταίριασμα λέξεων-κλειδιών (**BM25** — ιδανικό για κωδικούς σφάλματος, ονόματα συναρτήσεων, IDs) με σημασιολογική ομοιότητα (**kNN cosine similarity**).

## Reciprocal Rank Fusion (RRF)
Για να συγχωνευθούν οι βαθμολογίες από τα δύο συστήματα χωρίς χειροκίνητο κανονικοποιητή βαρών, χρησιμοποιείται ο τύπος RRF:
$$	ext{RRF}(d) = \sum_{r \in R} rac{1}{k + 	ext{rank}_r(d)}$$
όπου συνήθως $k = 60$.

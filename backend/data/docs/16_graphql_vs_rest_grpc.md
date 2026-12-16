# Σύγκριση Πρωτοκόλλων API: REST vs GraphQL vs gRPC

## Πίνακας Επιλογής
- **REST (JSON/HTTP):** Απλό caching μέσω HTTP, καθολική υποστήριξη, ιδανικό για public APIs και CRUD πόρους. Μπορεί να εμφανίσει over-fetching.
- **GraphQL:** Ένα endpoint (`POST /graphql`), ο client ζητά ακριβώς τα πεδία που χρειάζεται. Ιδανικό για mobile apps με σύνθετα nested δεδομένα. Απαιτεί προστασία βάθους query (query depth limiting).
- **gRPC (Protobuf/HTTP2):** Δυαδικό πρωτόκολλο (binary), αυστηρά συμβόλαια `.proto`, streaming διπλής κατεύθυνσης. Ιδανικό για εσωτερικά microservices υψηλής ταχύτητας.

# Real-Time Επικοινωνία: WebSockets vs Server-Sent Events (SSE)

## Διαφορές & Χρήση
- **Server-Sent Events (SSE):** Μονόδρομη ροή (Server → Client) πάνω από κλασικό HTTP (`Content-Type: text/event-stream`), αυτόματη επανασύνδεση από τον browser. Ιδανικό για streaming απαντήσεων LLM και live notifications.
- **WebSockets (`ws://` / `wss://`):** Αμφίδρομη (full-duplex) επικοινωνία χαμηλής καθυστέρησης. Ιδανικό για multiplayer εφαρμογές, live chat και collaborative editing.

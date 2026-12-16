# Σύγκριση Structured Outputs: OpenAI SDK vs Google GenAI SDK

## Διαφορές Υλοποίησης
- **Google GenAI SDK (`google-genai`):** Ορίζουμε `response_mime_type="application/json"` και `response_schema=MyPydanticModel` μέσα στο `types.GenerateContentConfig`. Το μοντέλο επιστρέφει επικυρωμένο JSON string στο `response.text`.
- **OpenAI Python SDK (`openai`):** Χρησιμοποιεί τη μέθοδο `client.beta.chat.completions.parse(..., response_format=MyPydanticModel)` και επιστρέφει έτοιμο parsed αντικείμενο στο `message.parsed`.

## Πότε επιλέγουμε ποιο μοτίβο
Και στις δύο βιβλιοθήκες, η χρήση Pydantic schemas εξαλείφει το χειροκίνητο regex parsing και εγγυάται ότι τα υποχρεωτικά πεδία και οι τύποι δεδομένων (`bool`, `list`, `Optional`) τηρούνται αυστηρά.

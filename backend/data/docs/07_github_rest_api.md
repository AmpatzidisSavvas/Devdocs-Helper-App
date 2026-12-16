# GitHub REST API — Pagination, Rate Limits & Auth

## Authentication & Headers
Όλα τα αιτήματα στο GitHub REST API v3 πρέπει να στέλνουν:
- `Authorization: Bearer <API_KEY>`
- `Accept: application/vnd.github+json`
- `X-GitHub-Api-Version: 2022-11-28`

## Link Header Pagination
Για λίστες (π.χ. `GET /repos/{owner}/{repo}/issues`), το GitHub επιστρέφει έως `per_page=100` εγγραφές και περιλαμβάνει στο response header `Link` τα URLs για `rel="next"` και `rel="last"`.

## Rate Limits
- Αυθεντικοποιημένα αιτήματα: **5.000 αιτήματα/ώρα** ανά χρήστη/token.
- Όταν εξαντληθεί το όριο (`X-RateLimit-Remaining: 0`), επιστρέφεται HTTP `403` ή `429` με το timestamp επαναφοράς στο `X-RateLimit-Reset`.

# AWS S3 (boto3) — Presigned URLs & Multipart Upload

## Δημιουργία Presigned URL
Για ασφαλή προσωρινή πρόσβαση σε ιδιωτικά αρχεία S3 χωρίς έκθεση AWS credentials, παράγουμε presigned URL με `ExpiresIn` (σε δευτερόλεπτα):

```python
import boto3

s3 = boto3.client("s3", region_name="eu-central-1")
url = s3.generate_presigned_url(
    ClientMethod="get_object",
    Params={"Bucket": "my-private-docs", "Key": "reports/q4.pdf"},
    ExpiresIn=900,  # 15 λεπτά
)
```

## Όρια Μεταφόρτωσης S3
- Μεμονωμένο `PUT` object: έως **5 GB**.
- Multipart upload: υποχρεωτικό/συνιστώμενο για αρχεία άνω των **100 MB**, έως μέγιστο **5 TB** συνολικά.

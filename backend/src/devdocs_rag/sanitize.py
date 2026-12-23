import re

SECRET_PATTERNS = [
    (re.compile(r"\b(sk-[A-Za-z0-9_-]{12,})\b"), "<API_KEY>"),
    (re.compile(r"\b(AIza[0-9A-Za-z\-_]{20,})\b"), "<API_KEY>"),
    (re.compile(r"\b(whsec_[A-Za-z0-9_-]{10,})\b"), "<WEBHOOK_SECRET>"),
    (re.compile(r"(Bearer\s+)[A-Za-z0-9\-._~+/]+=*", re.IGNORECASE), r"\1<API_KEY>"),
    (
        re.compile(
            r'((?:api[_-]?key|secret|token|password)\s*[:=]\s*["\']?)[^"\'\s]{8,}(["\']?)',
            re.IGNORECASE,
        ),
        r"\1<API_KEY>\2",
    ),
]


def sanitize_text(text: str) -> str:
    cleaned = text
    for pattern, replacement in SECRET_PATTERNS:
        cleaned = pattern.sub(replacement, cleaned)
    return cleaned
HANDLES = r"(?:upi|ybl|ibl|axl|apl|paytm|oksbi|okaxis|okicici|okhdfcbank)"
UPI = (
    r"(?<![\w.-])[\w.-]{2,}@(?:\s" + HANDLES + r"|[A-Za-z]{2,})"
    r"(?![\w-])(?!\.(?:com|in|org|net|co|edu|ac)\b)"
)
PAN = (
    r"(?:(?<![A-Za-z0-9])|(?<=(?i:pan)))"
    r"(?:[A-Za-z]{5}\d{4}[A-Za-z]|[A-Z]{5} ?\d{4} ?[A-Z])"
    r"\b"
)
PHONE = (
    r"(?<!(?i:order id ))(?<!(?i:transaction ref ))"
    r"(?<!\d)(?:\+?91[\s-]?|0)?"
    r"(?:[6-9]\d{4}[\s-]?\d{5}"
    r"|[6-9]\d{2}[\s-]\d{3}[\s-]\d{4}"
    r"|[6-9]\d(?: \d{2}){4})"
    r"(?!\d)"
)
IFSC = r"\b(?i:[A-Z]{4}0[A-Z0-9]{6})\b"

AADHAAR = r"(?<!\d)[2-9]\d{3}[\s-]?\d{4}[\s-]?\d{4}(?!\d)"

BANK = (
    r"(?i:(?<=account )|(?<=account: )|(?<=account is )"
    r"|(?<=account no )|(?<=account no: )|(?<=account no\. )"
    r"|(?<=account number )|(?<=account number: )|(?<=account number is )"
    r"|(?<=acc )|(?<=acc: )|(?<=acc no )|(?<=a/c )|(?<=a/c: )|(?<=a/c no )|(?<=a/c no\. ))"
    r"\d{9,18}(?!\d)"
)
CARD = (
    r"(?<!\d)(?:\d{4}(?:[\s-]?\d{4}){3}"
    r"|3[47]\d{2}[\s-]?\d{6}[\s-]?\d{5})(?!\d)"
)
EMAIL = (
    r"(?<![\w.+-])[\w.+-]+@(?:[\w-]+\.)+"
    r"(?i:com|in|org|net|edu|gov|io|ai|co|me|dev|info)(?![\w-])"
)
PATTERNS = {
    "EMAIL": EMAIL,
    "UPI": UPI,
    "PAN": PAN,
    "IFSC": IFSC,
    "BANK": BANK,
    "CARD": CARD,
    "PHONE": PHONE,
    "AADHAAR": AADHAAR,
}
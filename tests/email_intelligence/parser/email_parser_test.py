from app.core.email_intelligence.parser.email_parser import EmailParser

parser = EmailParser()

result = parser.parse(
    "ceo@enterprise.com",
    "Weekly Report",
    "Enterprise AI platform weekly progress report."
)

print(result)

assert result["status"] == "email_parsed"
assert result["sender"] == "ceo@enterprise.com"
assert result["empty"] is False

print("PASS | Email Parser")

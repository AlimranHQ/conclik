from app.core.email_intelligence.summary.email_summary import EmailSummary

engine = EmailSummary()

result = engine.generate(
    "ceo@enterprise.com",
    "Weekly Report"
)

print(result)

assert result["status"] == "email_summary_generated"
assert result["ai"] is True

print("PASS | AI Email Summary")

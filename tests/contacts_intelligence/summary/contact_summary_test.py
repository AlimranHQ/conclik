from app.core.contacts_intelligence.summary.contact_summary import ContactSummary

engine = ContactSummary()

result = engine.generate(
    150,
    6
)

print(result)

assert result["status"] == "contact_summary_generated"
assert result["ai"] is True

print("PASS | AI Contact Summary")

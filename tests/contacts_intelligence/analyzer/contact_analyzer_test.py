from app.core.contacts_intelligence.analyzer.contact_analyzer import ContactAnalyzer

analyzer = ContactAnalyzer()

result = analyzer.analyze(
    "Enterprise Admin",
    "admin@enterprise.com",
    "+8801712345678"
)

print(result)

assert result["status"] == "contact_analyzed"
assert result["has_email"] is True
assert result["has_phone"] is True

print("PASS | Contact Analyzer")

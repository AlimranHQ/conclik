from app.core.email_intelligence.loader.email_loader import EmailLoader

loader = EmailLoader()

loader.load("enterprise_mail.eml")

result = loader.list()

print(result)

assert result["status"] == "email_loader_ready"
assert "enterprise_mail.eml" in result["files"]

print("PASS | Email Loader Foundation")

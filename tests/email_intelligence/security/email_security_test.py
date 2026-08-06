from app.core.email_intelligence.security.email_security import EmailSecurity

security = EmailSecurity()

result = security.authorize(
    "enterprise_admin",
    "analyze"
)

print(result)

assert result["status"] == "email_security_checked"
assert result["authorized"] is True

print("PASS | Email Security Integration")

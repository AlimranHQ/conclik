from app.core.contacts_intelligence.security.contacts_security import ContactsSecurity

security = ContactsSecurity()

result = security.authorize(
    "enterprise_admin",
    "analyze"
)

print(result)

assert result["status"] == "contacts_security_checked"
assert result["authorized"] is True

print("PASS | Contacts Security Integration")

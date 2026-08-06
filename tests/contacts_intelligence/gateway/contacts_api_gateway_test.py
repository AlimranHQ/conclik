from app.core.contacts_intelligence.gateway.contacts_api_gateway import ContactsAPIGateway

gateway = ContactsAPIGateway()

result = gateway.execute(
    "enterprise_admin",
    "analyze"
)

print(result)

assert result["status"] == "contacts_api_ready"
assert result["authorized"] is True

print("PASS | Contacts API Gateway")

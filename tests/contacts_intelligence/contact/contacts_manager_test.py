from app.core.contacts_intelligence.contact.contacts_manager import ContactsManager

manager = ContactsManager()

manager.add(
    "Enterprise Admin",
    "admin@enterprise.com"
)

result = manager.info("Enterprise Admin")

print(result)

assert result["status"] == "contact_ready"
assert result["contact"]["email"] == "admin@enterprise.com"

print("PASS | Contacts Manager")

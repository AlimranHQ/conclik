from app.core.contacts_intelligence.loader.contacts_loader import ContactsLoader

loader = ContactsLoader()

loader.load("enterprise_contacts.vcf")

result = loader.list()

print(result)

assert result["status"] == "contacts_loader_ready"
assert "enterprise_contacts.vcf" in result["files"]

print("PASS | Contacts Loader Foundation")

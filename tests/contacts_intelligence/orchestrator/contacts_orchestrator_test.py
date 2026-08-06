from app.core.contacts_intelligence.orchestrator.contacts_orchestrator import ContactsOrchestrator

engine = ContactsOrchestrator()

result = engine.execute(
    "enterprise_admin",
    "enterprise_contacts.vcf"
)

print(result)

assert result["status"] == "contacts_intelligence_ready"

print("PASS | Contacts Intelligence Orchestrator")

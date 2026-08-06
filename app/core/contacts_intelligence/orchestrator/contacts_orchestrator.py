from app.core.contacts_intelligence.loader.contacts_loader import ContactsLoader
from app.core.contacts_intelligence.contact.contacts_manager import ContactsManager
from app.core.contacts_intelligence.gateway.contacts_api_gateway import ContactsAPIGateway


class ContactsOrchestrator:

    def __init__(self):
        self.loader = ContactsLoader()
        self.manager = ContactsManager()
        self.gateway = ContactsAPIGateway()

    def execute(self, user, filename):

        security = self.gateway.execute(
            user,
            "analyze"
        )

        if not security["authorized"]:
            return {
                "status": "contacts_execution_blocked",
                "security": security
            }

        self.loader.load(filename)
        self.manager.add(
            "Enterprise Admin",
            "admin@enterprise.com"
        )

        return {
            "status": "contacts_intelligence_ready",
            "contacts": filename,
            "security": security
        }

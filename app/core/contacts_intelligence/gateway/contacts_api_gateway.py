from app.core.contacts_intelligence.security.contacts_security import ContactsSecurity


class ContactsAPIGateway:

    def __init__(self):
        self.security = ContactsSecurity()

    def execute(self, user, action):

        security = self.security.authorize(
            user,
            action
        )

        if not security["authorized"]:
            return {
                "status": "contacts_api_blocked",
                "security": security
            }

        return {
            "status": "contacts_api_ready",
            "authorized": True,
            "security": security
        }

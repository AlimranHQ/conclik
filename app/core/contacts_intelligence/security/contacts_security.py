from app.core.security_foundation.gateway.security_gateway import SecurityGateway


class ContactsSecurity:

    def __init__(self):
        self.gateway = SecurityGateway()

    def authorize(self, user, action):

        security = self.gateway.authorize(
            user,
            "contacts",
            action,
            "Contacts Intelligence Request"
        )

        return {
            "status": "contacts_security_checked",
            "authorized": security["authorized"],
            "security": security
        }

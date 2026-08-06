from app.core.security_foundation.gateway.security_gateway import SecurityGateway


class EmailSecurity:

    def __init__(self):
        self.gateway = SecurityGateway()

    def authorize(self, user, action):

        security = self.gateway.authorize(
            user,
            "email",
            action,
            "Email Intelligence Request"
        )

        return {
            "status": "email_security_checked",
            "authorized": security["authorized"],
            "security": security
        }

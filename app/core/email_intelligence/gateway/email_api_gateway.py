from app.core.email_intelligence.security.email_security import EmailSecurity


class EmailAPIGateway:

    def __init__(self):
        self.security = EmailSecurity()

    def execute(self, user, action):

        security = self.security.authorize(
            user,
            action
        )

        if not security["authorized"]:
            return {
                "status": "email_api_blocked",
                "security": security
            }

        return {
            "status": "email_api_ready",
            "authorized": True,
            "security": security
        }

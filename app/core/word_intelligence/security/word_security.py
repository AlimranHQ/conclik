from app.core.security_foundation.gateway.security_gateway import SecurityGateway


class WordSecurity:

    def __init__(self):
        self.gateway = SecurityGateway()

    def authorize(self, user, action):

        security = self.gateway.authorize(
            user,
            "word",
            action,
            "Word Intelligence Request"
        )

        return {
            "status": "word_security_checked",
            "authorized": security["authorized"],
            "security": security
        }

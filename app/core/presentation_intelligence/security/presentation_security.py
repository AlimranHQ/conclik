from app.core.security_foundation.gateway.security_gateway import SecurityGateway


class PresentationSecurity:

    def __init__(self):
        self.gateway = SecurityGateway()

    def authorize(self, user, action):

        security = self.gateway.authorize(
            user,
            "presentation",
            action,
            "Presentation Intelligence Request"
        )

        return {
            "status": "presentation_security_checked",
            "authorized": security["authorized"],
            "security": security
        }

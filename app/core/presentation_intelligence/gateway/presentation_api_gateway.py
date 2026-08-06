from app.core.presentation_intelligence.security.presentation_security import PresentationSecurity


class PresentationAPIGateway:

    def __init__(self):
        self.security = PresentationSecurity()

    def execute(self, user, action):

        security = self.security.authorize(
            user,
            action
        )

        if not security["authorized"]:
            return {
                "status": "presentation_api_blocked",
                "security": security
            }

        return {
            "status": "presentation_api_ready",
            "authorized": True,
            "security": security
        }

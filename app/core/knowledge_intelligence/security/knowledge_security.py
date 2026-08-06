from app.core.security_foundation.gateway.security_gateway import SecurityGateway


class KnowledgeSecurity:

    def __init__(self):
        self.security = SecurityGateway()

    def authorize(self, user, action):

        security = self.security.authorize(
            user,
            "knowledge",
            action,
            "knowledge_access_request"
        )

        return {
            "status": "knowledge_security_checked",
            "authorized": security["authorized"],
            "security": security
        }

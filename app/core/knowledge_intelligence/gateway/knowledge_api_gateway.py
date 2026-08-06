from app.core.knowledge_intelligence.security.knowledge_security import KnowledgeSecurity


class KnowledgeAPIGateway:

    def __init__(self):
        self.security = KnowledgeSecurity()

    def access(self, user, action):

        security = self.security.authorize(
            user,
            action
        )

        return {
            "status": "knowledge_api_ready",
            "authorized": security["authorized"],
            "security": security
        }

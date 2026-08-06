from app.core.knowledge_intelligence.gateway.knowledge_api_gateway import KnowledgeAPIGateway


class KnowledgeOrchestrator:

    def __init__(self):
        self.gateway = KnowledgeAPIGateway()

    def run(self, knowledge_source):

        security = self.gateway.access(
            "enterprise_admin",
            "analyze"
        )

        return {
            "status": "knowledge_intelligence_ready",
            "source": knowledge_source,
            "security": security
        }

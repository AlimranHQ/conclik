from app.core.knowledge_service.providers.base.knowledge_provider import KnowledgeProvider


class TestProvider(KnowledgeProvider):

    def get_knowledge(self, query):

        return {
            "status": "knowledge_found",
            "query": query,
            "source": "test_provider"
        }

from app.core.search_intelligence.gateway.search_api_gateway import SearchAPIGateway


class SearchOrchestrator:

    def __init__(self):
        self.gateway = SearchAPIGateway()

    def run(self, query):

        security = self.gateway.access(
            "enterprise_admin",
            "analyze"
        )

        return {
            "status": "search_intelligence_ready",
            "query": query,
            "security": security
        }

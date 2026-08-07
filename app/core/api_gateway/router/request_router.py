class RequestRouter:

    def route(self, endpoint):

        routes = {
            "/knowledge": "KnowledgeService",
            "/search": "SearchService",
            "/assistant": "AssistantService",
            "/workflow": "WorkflowService"
        }

        return {
            "status": "request_routed",
            "endpoint": endpoint,
            "service": routes.get(endpoint, "UnknownService"),
            "found": endpoint in routes
        }

from app.core.search_intelligence.security.search_security import SearchSecurity


class SearchAPIGateway:

    def __init__(self):
        self.security = SearchSecurity()

    def access(self, user, action):

        security = self.security.authorize(
            user,
            action
        )

        return {
            "status": "search_api_ready",
            "authorized": security["authorized"],
            "security": security
        }

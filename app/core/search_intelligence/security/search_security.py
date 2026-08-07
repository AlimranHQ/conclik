from app.core.security_foundation.gateway.security_gateway import SecurityGateway


class SearchSecurity:

    def __init__(self):
        self.security = SecurityGateway()

    def authorize(self, user, action):

        security = self.security.authorize(
            user,
            "search",
            action,
            "search_access_request"
        )

        return {
            "status": "search_security_checked",
            "authorized": security["authorized"],
            "security": security
        }

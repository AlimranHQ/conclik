from app.core.security_foundation.gateway.security_gateway import SecurityGateway


class CalendarSecurity:

    def __init__(self):
        self.gateway = SecurityGateway()

    def authorize(self, user, action):

        security = self.gateway.authorize(
            user,
            "calendar",
            action,
            "Calendar Intelligence Request"
        )

        return {
            "status": "calendar_security_checked",
            "authorized": security["authorized"],
            "security": security
        }

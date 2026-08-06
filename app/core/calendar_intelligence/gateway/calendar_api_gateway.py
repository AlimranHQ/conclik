from app.core.calendar_intelligence.security.calendar_security import CalendarSecurity


class CalendarAPIGateway:

    def __init__(self):
        self.security = CalendarSecurity()

    def execute(self, user, action):

        security = self.security.authorize(
            user,
            action
        )

        if not security["authorized"]:
            return {
                "status": "calendar_api_blocked",
                "security": security
            }

        return {
            "status": "calendar_api_ready",
            "authorized": True,
            "security": security
        }

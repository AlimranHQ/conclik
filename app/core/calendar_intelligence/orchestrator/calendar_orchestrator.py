from app.core.calendar_intelligence.loader.calendar_loader import CalendarLoader
from app.core.calendar_intelligence.calendar.calendar_manager import CalendarManager
from app.core.calendar_intelligence.gateway.calendar_api_gateway import CalendarAPIGateway


class CalendarOrchestrator:

    def __init__(self):
        self.loader = CalendarLoader()
        self.manager = CalendarManager()
        self.gateway = CalendarAPIGateway()

    def execute(self, user, filename):

        security = self.gateway.execute(
            user,
            "analyze"
        )

        if not security["authorized"]:
            return {
                "status": "calendar_execution_blocked",
                "security": security
            }

        self.loader.load(filename)
        self.manager.open("Work")

        return {
            "status": "calendar_intelligence_ready",
            "calendar": filename,
            "security": security
        }

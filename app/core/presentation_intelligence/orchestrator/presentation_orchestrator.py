from app.core.presentation_intelligence.loader.presentation_loader import PresentationLoader
from app.core.presentation_intelligence.slide.slide_manager import SlideManager
from app.core.presentation_intelligence.gateway.presentation_api_gateway import PresentationAPIGateway


class PresentationOrchestrator:

    def __init__(self):
        self.loader = PresentationLoader()
        self.slide = SlideManager()
        self.gateway = PresentationAPIGateway()

    def execute(self, user, filename):

        security = self.gateway.execute(
            user,
            "analyze"
        )

        if not security["authorized"]:
            return {
                "status": "presentation_execution_blocked",
                "security": security
            }

        self.loader.load(filename)
        self.slide.open(filename)

        return {
            "status": "presentation_intelligence_ready",
            "presentation": filename,
            "security": security
        }

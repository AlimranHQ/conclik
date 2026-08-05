from app.core.graphics_intelligence.api_gateway.graphics_gateway import GraphicsGateway


class GraphicsOrchestrator:

    def __init__(self):
        self.gateway = GraphicsGateway()

    def execute(self, request):

        result = self.gateway.request(request)

        return {
            "status": "graphics_orchestration_complete",
            "request": request,
            "pipeline": result
        }

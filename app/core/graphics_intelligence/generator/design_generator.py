from app.core.graphics_intelligence.prompt_engine.graphics_prompt_engine import GraphicsPromptEngine


class DesignGenerator:

    def __init__(self):
        self.prompt_engine = GraphicsPromptEngine()

    def generate(self, request):

        prompt = self.prompt_engine.generate(request)

        return {
            "status": "design_generation_ready",
            "prompt": prompt["prompt"],
            "design": {
                "type": "graphic",
                "style": prompt["style"],
                "quality": prompt["quality"]
            }
        }

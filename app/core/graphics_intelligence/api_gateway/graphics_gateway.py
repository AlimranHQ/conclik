from app.core.graphics_intelligence.generator.design_generator import DesignGenerator
from app.core.graphics_intelligence.quality_analyzer.design_quality_analyzer import DesignQualityAnalyzer


class GraphicsGateway:

    def __init__(self):
        self.generator = DesignGenerator()
        self.analyzer = DesignQualityAnalyzer()

    def request(self, prompt):

        design = self.generator.generate(prompt)

        quality = self.analyzer.analyze(
            design["design"]
        )

        return {
            "status": "graphics_api_ready",
            "request": prompt,
            "design": design,
            "quality": quality
        }

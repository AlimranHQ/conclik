from app.core.skill_sdk.base.base_skill import BaseSkill


class GraphicsSkill(BaseSkill):

    def __init__(self):
        super().__init__("graphics_design", "1.0")

    def describe(self):
        return {
            "status": "graphics_skill_ready",
            "skill": self.name,
            "version": self.version,
            "capabilities": [
                "logo_design",
                "thumbnail_design",
                "banner_design"
            ]
        }

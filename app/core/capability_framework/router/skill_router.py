from app.core.capability_framework.loader.skill_loader import SkillLoader

class SkillRouter:

    def __init__(self):
        self.loader = SkillLoader()

    def route(self, skill):
        return self.loader.load(skill)

    def status(self):
        return {
            "status": "skill_router_ready"
        }

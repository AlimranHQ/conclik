from app.core.capability_framework.manager.capability_manager import CapabilityManager


class SkillLoader:

    def __init__(self):
        self.manager = CapabilityManager()


    def load(self, skill):

        result = self.manager.enable(skill)

        return {
            "status": "skill_loaded",
            "skill": skill,
            "security": result
        }


    def runtime(self):

        return {
            "status": "skill_loader_ready",
            "capabilities": self.manager.list()
        }

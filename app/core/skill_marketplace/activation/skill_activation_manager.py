class SkillActivationManager:

    def __init__(self):
        self.active_skills = set()

    def activate(self, skill):
        self.active_skills.add(skill)

        return {
            "status": "skill_activated",
            "skill": skill
        }

    def deactivate(self, skill):
        self.active_skills.discard(skill)

        return {
            "status": "skill_deactivated",
            "skill": skill
        }

    def status(self, skill):
        return {
            "status": "activation_status_ready",
            "skill": skill,
            "active": skill in self.active_skills
        }

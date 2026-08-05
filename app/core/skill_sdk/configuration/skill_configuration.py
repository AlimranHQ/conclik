class SkillConfiguration:

    def __init__(self):
        self.config = {}

    def set(self, skill, settings):
        self.config[skill] = settings
        return {
            "status": "configuration_saved",
            "skill": skill
        }

    def get(self, skill):
        return {
            "status": "configuration_ready",
            "skill": skill,
            "settings": self.config.get(skill, {})
        }

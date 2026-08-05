class BaseSkill:

    def __init__(self, name, version="1.0"):
        self.name = name
        self.version = version
        self.status = "initialized"

    def metadata(self):
        return {
            "name": self.name,
            "version": self.version,
            "status": self.status
        }

    def initialize(self):
        self.status = "ready"
        return {
            "status": "skill_ready",
            "skill": self.name
        }

    def execute(self, context=None):
        return {
            "status": "not_implemented",
            "skill": self.name,
            "context": context
        }

class SkillPackage:

    def __init__(self, name, version="1.0"):
        self.name = name
        self.version = version

    def build(self):
        return {
            "status": "package_ready",
            "package": self.name,
            "version": self.version
        }

class SkillManifest:

    def __init__(self, name, version, author="Conclik"):
        self.name = name
        self.version = version
        self.author = author

    def export(self):
        return {
            "status": "manifest_ready",
            "name": self.name,
            "version": self.version,
            "author": self.author
        }

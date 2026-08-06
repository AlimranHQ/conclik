class SkillVersionManager:

    def __init__(self):
        self.versions = {}

    def register(self, skill, version):

        if skill not in self.versions:
            self.versions[skill] = []

        if version not in self.versions[skill]:
            self.versions[skill].append(version)

        return {
            "status": "version_registered",
            "skill": skill,
            "versions": self.versions[skill]
        }

    def latest(self, skill):

        versions = self.versions.get(skill, [])

        return {
            "status": "latest_version_ready",
            "skill": skill,
            "latest": versions[-1] if versions else None
        }

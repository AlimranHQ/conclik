class SkillRegistry:

    def __init__(self):
        self.skills = {}

    def register(self, name, version, author, capabilities):

        self.skills[name] = {
            "name": name,
            "version": version,
            "author": author,
            "capabilities": capabilities,
            "status": "registered"
        }

        return {
            "status": "skill_registered",
            "skill": self.skills[name]
        }

    def get(self, name):

        return self.skills.get(name)

    def list(self):

        return {
            "status": "registry_ready",
            "total": len(self.skills),
            "skills": self.skills
        }

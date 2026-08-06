from app.core.skill_marketplace.dependency.skill_dependency_manager import SkillDependencyManager


class SkillInstaller:

    def __init__(self):
        self.dependency = SkillDependencyManager()
        self.installed = []

    def install(self, skill):

        deps = self.dependency.resolve(skill)

        self.installed.append(skill)

        return {
            "status": "skill_installed",
            "skill": skill,
            "dependencies": deps["dependencies"]
        }

    def list(self):

        return {
            "status": "installation_ready",
            "installed": self.installed
        }

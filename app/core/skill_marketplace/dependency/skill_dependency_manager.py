class SkillDependencyManager:

    def __init__(self):
        self.dependencies = {}

    def register(self, skill, requires):

        self.dependencies[skill] = requires

        return {
            "status": "dependency_registered",
            "skill": skill,
            "requires": requires
        }

    def resolve(self, skill):

        return {
            "status": "dependency_resolved",
            "skill": skill,
            "dependencies": self.dependencies.get(skill, [])
        }

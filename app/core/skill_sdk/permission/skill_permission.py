class SkillPermission:

    def __init__(self):
        self.permissions = {}

    def grant(self, skill, permission):
        self.permissions.setdefault(skill, set()).add(permission)
        return {
            "status": "permission_granted",
            "skill": skill,
            "permission": permission
        }

    def check(self, skill, permission):
        allowed = permission in self.permissions.get(skill, set())
        return {
            "status": "permission_checked",
            "allowed": allowed
        }

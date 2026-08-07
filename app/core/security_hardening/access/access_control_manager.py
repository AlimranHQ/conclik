class AccessControlManager:

    def __init__(self):
        self.permissions = {}

    def grant(self, user, resource, action):

        key = f"{user}:{resource}"

        self.permissions[key] = action

        return {
            "status": "permission_granted",
            "user": user,
            "resource": resource,
            "action": action,
            "count": len(self.permissions)
        }

    def check(self, user, resource, action):

        key = f"{user}:{resource}"

        allowed = (
            key in self.permissions
            and self.permissions[key] == action
        )

        return {
            "status": "access_checked",
            "user": user,
            "resource": resource,
            "action": action,
            "allowed": allowed
        }

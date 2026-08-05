class IdentityManager:

    def __init__(self):

        self.users = {
            "enterprise_admin": {
                "role": "admin",
                "status": "active"
            }
        }

    def authenticate(self, user):

        identity = self.users.get(user)

        if identity:
            return {
                "status": "identity_verified",
                "user": user,
                "role": identity["role"],
                "active": True
            }

        return {
            "status": "identity_failed",
            "active": False
        }

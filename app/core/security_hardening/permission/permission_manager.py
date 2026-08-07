class PermissionManager:

    def __init__(self):
        self.permissions = []

    def assign(self, subject, permission):

        entry = {
            "subject": subject,
            "permission": permission
        }

        self.permissions.append(entry)

        return {
            "status": "permission_assigned",
            "entry": entry,
            "count": len(self.permissions)
        }


    def check(self, subject, permission):

        allowed = False

        for item in self.permissions:

            if (
                item["subject"] == subject
                and item["permission"] == permission
            ):
                allowed = True

        return {
            "status": "permission_checked",
            "subject": subject,
            "permission": permission,
            "allowed": allowed
        }

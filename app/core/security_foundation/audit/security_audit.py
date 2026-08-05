from datetime import datetime


class SecurityAudit:

    def __init__(self):
        self.logs = []

    def record(self, user, skill, action):

        entry = {
            "timestamp": str(datetime.now()),
            "user": user,
            "skill": skill,
            "action": action
        }

        self.logs.append(entry)

        return {
            "status": "audit_recorded",
            "entry": entry
        }

    def history(self):

        return {
            "status": "audit_ready",
            "total_logs": len(self.logs),
            "logs": self.logs
        }

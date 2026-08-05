from datetime import datetime

class SkillLogger:

    def __init__(self):
        self.logs = []

    def log(self, skill, action):
        entry = {
            "timestamp": str(datetime.now()),
            "skill": skill,
            "action": action
        }
        self.logs.append(entry)
        return {
            "status": "log_recorded",
            "entry": entry
        }

    def history(self):
        return {
            "status": "logger_ready",
            "total_logs": len(self.logs),
            "logs": self.logs
        }

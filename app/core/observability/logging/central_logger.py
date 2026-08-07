class CentralLogger:

    def __init__(self):
        self.logs = []

    def log(self, level, service, message):

        entry = {
            "level": level,
            "service": service,
            "message": message
        }

        self.logs.append(entry)

        return {
            "status": "log_created",
            "entry": entry,
            "count": len(self.logs)
        }

    def list_logs(self):

        return {
            "status": "logs_available",
            "logs": self.logs,
            "count": len(self.logs)
        }

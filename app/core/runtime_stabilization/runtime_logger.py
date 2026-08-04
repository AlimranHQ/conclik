"""
Conclik Unified Runtime Logger V1
"""


class RuntimeLogger:

    def __init__(self):

        self.logs = []


    async def log(self, level, component, message):

        entry = {
            "level": level,
            "component": component,
            "message": message,
        }

        self.logs.append(entry)

        return {
            "status": "logged",
            "entry": entry,
        }


    async def info(self, component, message):

        return await self.log(
            "INFO",
            component,
            message,
        )


    async def warning(self, component, message):

        return await self.log(
            "WARNING",
            component,
            message,
        )


    async def error(self, component, message):

        return await self.log(
            "ERROR",
            component,
            message,
        )


    async def get_logs(self):

        return {
            "status": "logs_ready",
            "count": len(self.logs),
            "logs": self.logs,
        }


runtime_logger = RuntimeLogger()

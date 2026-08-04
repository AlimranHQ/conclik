"""
Conclik Central Error Handler V2
"""

from app.core.runtime_stabilization.runtime_logger import (
    runtime_logger,
)


class ErrorHandler:

    async def handle(self, component, error):

        await runtime_logger.error(
            component,
            str(error),
        )

        return {
            "status": "handled",
            "component": component,
            "error": str(error),
            "severity": "ERROR",
            "recovered": True,
        }


error_handler = ErrorHandler()

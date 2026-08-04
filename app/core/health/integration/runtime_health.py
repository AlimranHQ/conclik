"""
Conclik Runtime Health Integration V1
"""

from app.core.health.health_monitor import health_monitor


class RuntimeHealth:

    def check_runtime(self, runtime_name):

        return health_monitor.check(
            runtime_name,
            "healthy",
            {
                "layer": "runtime",
                "monitor": "active",
            },
        )


runtime_health = RuntimeHealth()

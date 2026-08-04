"""
Conclik Health Monitor V1
"""

from app.core.health.health_status import HealthStatus


class HealthMonitor:

    def check(self, component, status="healthy", details=None):

        health = HealthStatus(
            component=component,
            status=status,
            details=details,
        )

        return {
            "status": "health_checked",
            "health": health.to_dict(),
        }


health_monitor = HealthMonitor()

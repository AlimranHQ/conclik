"""
Conclik Health Status V1
"""


class HealthStatus:

    def __init__(
        self,
        component,
        status="unknown",
        details=None,
    ):

        self.component = component
        self.status = status
        self.details = details or {}

    def to_dict(self):

        return {
            "component": self.component,
            "status": self.status,
            "details": self.details,
        }

class SecurityMonitor:

    def __init__(self):
        self.events = []

    def monitor(self, event, risk="low"):

        record = {
            "event": event,
            "risk": risk,
            "status": "monitored"
        }

        self.events.append(record)

        return {
            "status": "monitoring_complete",
            "record": record
        }


    def report(self):

        return {
            "status": "security_monitor_ready",
            "total_events": len(self.events),
            "events": self.events
        }

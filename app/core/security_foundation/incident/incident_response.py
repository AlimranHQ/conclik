class IncidentResponse:

    def __init__(self):
        self.incidents = []

    def create_incident(self, issue, severity):

        incident = {
            "issue": issue,
            "severity": severity,
            "status": "detected"
        }

        self.incidents.append(incident)

        return {
            "status": "incident_created",
            "incident": incident
        }


    def recover(self):

        return {
            "status": "recovery_ready",
            "mode": "safe_restore"
        }

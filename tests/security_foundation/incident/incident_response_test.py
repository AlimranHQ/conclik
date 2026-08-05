from app.core.security_foundation.incident.incident_response import IncidentResponse


response = IncidentResponse()

incident = response.create_incident(
    "suspicious_skill_activity",
    "high"
)

print(incident)

recovery = response.recover()

print(recovery)

assert incident["status"] == "incident_created"
assert recovery["status"] == "recovery_ready"

print("PASS | Incident Response & Recovery Foundation")

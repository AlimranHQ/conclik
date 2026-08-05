from app.core.security_foundation.core.security_manager import SecurityManager
from app.core.security_foundation.validation.input_validator import InputValidator
from app.core.security_foundation.threat_detection.threat_detector import ThreatDetector


class SecureRuntime:

    def __init__(self):
        self.security = SecurityManager()
        self.validator = InputValidator()
        self.threat = ThreatDetector()

    def execute(self, skill, request):

        validation = self.validator.validate(request)

        if not validation["valid"]:
            return {
                "status": "blocked",
                "reason": "invalid_input"
            }

        threat = self.threat.analyze(request)

        if threat["threat_detected"]:
            return {
                "status": "blocked",
                "reason": "threat_detected"
            }

        authorization = self.security.authorize(
            skill,
            "execute"
        )

        return {
            "status": "secure_execution_ready",
            "authorization": authorization
        }

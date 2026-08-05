from app.core.security_foundation.threat_detection.threat_detector import ThreatDetector

detector = ThreatDetector()

result = detector.analyze(
    "Create AI logo"
)

print(result)

assert result["status"] == "threat_analysis_complete"
assert result["threat_detected"] is False

print("PASS | Threat Detection Foundation")

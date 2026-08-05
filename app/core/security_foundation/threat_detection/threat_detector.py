class ThreatDetector:

    def analyze(self, request):

        suspicious = False

        blocked_terms = [
            "attack",
            "exploit",
            "malware"
        ]

        for term in blocked_terms:
            if term in request.lower():
                suspicious = True

        return {
            "status": "threat_analysis_complete",
            "request": request,
            "threat_detected": suspicious,
            "risk_level": "high" if suspicious else "low"
        }

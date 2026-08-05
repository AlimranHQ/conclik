class ConfidenceEngine:

    def calculate(self, trust_score, evidence_count):

        confidence = min(
            100,
            int((trust_score * 0.7) + (evidence_count * 7.5))
        )

        if confidence >= 95:
            level = "very_high"
        elif confidence >= 85:
            level = "high"
        elif confidence >= 70:
            level = "medium"
        else:
            level = "low"

        return {
            "status": "confidence_ready",
            "confidence": confidence,
            "level": level
        }

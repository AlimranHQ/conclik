class TrustScoreEngine:

    def calculate(self, data):

        score = 100

        if data.get("runtime") != "healthy":
            score -= 20

        if data.get("security") != "secure":
            score -= 30

        if data.get("recovery_events", 0) > 0:
            score -= 10

        if score < 0:
            score = 0

        return {
            "status": "trust_calculated",
            "score": score,
            "level": self._level(score)
        }


    def _level(self, score):

        if score >= 90:
            return "excellent"

        if score >= 70:
            return "good"

        if score >= 50:
            return "moderate"

        return "needs_attention"

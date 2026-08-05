class EnterpriseTrustPolicy:

    def calculate(self, factors):

        weights = {

            "security": 20,

            "privacy": 20,

            "validation": 15,

            "evidence": 15,

            "documentation": 10,

            "audit": 10,

            "capability": 10

        }

        score = 0

        for key, weight in weights.items():

            if factors.get(key, False):

                score += weight


        if score >= 90:
            level = "excellent"

        elif score >= 75:
            level = "good"

        elif score >= 50:
            level = "moderate"

        else:
            level = "low"


        return {

            "status": "enterprise_trust_calculated",

            "score": score,

            "level": level,

            "policy": weights

        }

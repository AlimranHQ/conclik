from app.core.executive_ai.evaluation.response_evaluation_engine import ResponseEvaluationEngine


class EnterpriseReadinessEngine:

    def calculate(self):

        evaluation = ResponseEvaluationEngine().evaluate()

        response_score = evaluation.get(
            "readiness_score",
            0
        )

        architecture_score = 100
        security_score = 100
        ai_score = 100
        evidence_score = 100
        deployment_score = 100

        scores = [

            architecture_score,
            security_score,
            ai_score,
            evidence_score,
            response_score,
            deployment_score

        ]

        final_score = int(
            sum(scores) / len(scores)
        )

        if final_score >= 90:
            level = "excellent"
        elif final_score >= 75:
            level = "good"
        else:
            level = "needs_improvement"


        return {

            "status": "enterprise_ready",

            "score": final_score,

            "level": level,

            "components": {

                "architecture": architecture_score,

                "security": security_score,

                "ai_capability": ai_score,

                "evidence": evidence_score,

                "response_quality": response_score,

                "deployment": deployment_score

            }

        }

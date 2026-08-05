from app.core.executive_ai.readiness.enterprise_readiness_engine import EnterpriseReadinessEngine
from app.core.executive_ai.evaluation.response_evaluation_engine import ResponseEvaluationEngine
from app.core.executive_ai.trust_policy.enterprise_trust_policy import EnterpriseTrustPolicy


class EnterpriseIntelligenceDashboard:

    def generate(self):

        readiness = EnterpriseReadinessEngine().calculate()

        evaluation = ResponseEvaluationEngine().evaluate()

        trust = EnterpriseTrustPolicy().calculate({

            "security": True,
            "privacy": True,
            "validation": True,
            "evidence": True,
            "documentation": True,
            "audit": True,
            "capability": True

        })


        return {

            "status": "dashboard_ready",

            "enterprise_readiness": readiness,

            "trust": trust,

            "evaluation": evaluation,

            "summary": {

                "readiness_score": readiness["score"],

                "trust_score": trust["score"],

                "trust_level": trust["level"]

            }

        }

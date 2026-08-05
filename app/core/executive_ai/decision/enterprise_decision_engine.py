from app.core.executive_ai.reporting.enterprise_intelligence_reporter import EnterpriseIntelligenceReporter


class EnterpriseDecisionEngine:

    def decide(self):

        report = EnterpriseIntelligenceReporter().generate()

        readiness = report["executive_summary"]["readiness_score"]

        trust = report["executive_summary"]["trust_score"]

        reasons = []

        if readiness >= 90:
            reasons.append("Enterprise readiness validated")

        if trust >= 90:
            reasons.append("Trust and security validated")

        if readiness >= 90 and trust >= 90:

            decision = "approve"

            confidence = 100

        elif readiness >= 70:

            decision = "review"

            confidence = 75

        else:

            decision = "reject"

            confidence = 50


        return {

            "status": "decision_ready",

            "decision": decision,

            "confidence": confidence,

            "reasons": reasons,

            "source": "Enterprise Intelligence Report"

        }

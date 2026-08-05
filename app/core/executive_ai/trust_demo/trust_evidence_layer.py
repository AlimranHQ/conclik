from app.core.trust.trust_score_engine import TrustScoreEngine
from app.core.executive_ai.evidence.evidence_collector import EvidenceCollector
from app.core.executive_ai.confidence.confidence_engine import ConfidenceEngine


class TrustEvidenceLayer:

    def demonstrate(self, topic="security"):

        trust_data = {
            "architecture": True,
            "security": True,
            "validation": True,
            "evidence": True,
            "audit": True
        }

        trust = TrustScoreEngine().calculate(trust_data)

        evidence = EvidenceCollector().collect(topic)

        trust_score = trust.get("score", 0)

        evidence_count = len(
            evidence.get("documents", [])
        )

        confidence = ConfidenceEngine().calculate(
            trust_score,
            evidence_count
        )

        return {

            "status": "trust_evidence_ready",

            "trust": trust,

            "evidence": evidence,

            "confidence": confidence

        }

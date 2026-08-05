from app.core.executive_ai.presentation.executive_presentation_engine import ExecutivePresentationEngine
from app.core.executive_ai.trust_demo.trust_evidence_layer import TrustEvidenceLayer


class EnterpriseDemoOrchestrator:

    def run(self, audience="enterprise"):

        presentation = ExecutivePresentationEngine().present(
            "Why should enterprises choose Conclik?",
            audience
        )

        trust_evidence = TrustEvidenceLayer().demonstrate(
            "security"
        )

        return {

            "status": "enterprise_demo_ready",

            "audience": audience,

            "presentation": presentation,

            "trust_evidence": trust_evidence,

            "confidence": trust_evidence["confidence"]

        }

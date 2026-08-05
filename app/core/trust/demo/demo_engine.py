from app.core.trust.trust_score_engine import TrustScoreEngine
from app.core.trust.showcase.capability_showcase import CapabilityShowcase


class EnterpriseDemoEngine:

    def present(self):

        trust = TrustScoreEngine().calculate({
            "runtime": "healthy",
            "security": "secure",
            "recovery_events": 0
        })

        capabilities = CapabilityShowcase().list_capabilities()

        return {
            "status": "demo_ready",
            "platform": "Conclik AI OS",
            "trust": trust,
            "capabilities": capabilities,
            "message": (
                "Welcome to Conclik AI OS. "
                "I am ready to explain my capabilities, architecture, "
                "security model and enterprise value."
            )
        }

from app.core.trust.trust_score_engine import TrustScoreEngine
from app.core.trust.showcase.capability_showcase import CapabilityShowcase
from app.core.trust.presentation.presentation_engine import PresentationEngine
from app.core.trust.knowledge.knowledge_presenter import KnowledgePresenter


class EnterpriseConversation:

    def respond(self, topic):

        trust = TrustScoreEngine().calculate({
            "runtime": "healthy",
            "security": "secure",
            "recovery_events": 0
        })

        return {
            "status": "conversation_ready",
            "trust": trust,
            "presentation": PresentationEngine().answer(topic),
            "knowledge": KnowledgePresenter().explain(topic),
            "capabilities": CapabilityShowcase().list_capabilities()
        }

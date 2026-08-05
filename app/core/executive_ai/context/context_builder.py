from app.core.trust.trust_score_engine import TrustScoreEngine
from app.core.trust.showcase.capability_showcase import CapabilityShowcase
from app.core.trust.presentation.presentation_engine import PresentationEngine
from app.core.trust.knowledge.knowledge_presenter import KnowledgePresenter

from app.core.executive_ai.registry.document_registry import DocumentRegistry
from app.core.executive_ai.validator.document_validator import DocumentValidator


class ExecutiveContextBuilder:

    def build(self, topic):

        registry = DocumentRegistry()

        document_result = registry.find(topic)

        document = document_result.get("document")

        validation = DocumentValidator().validate(document)

        trust = TrustScoreEngine().calculate({

            "runtime": "healthy",
            "security": "secure",
            "recovery_events": 0

        })

        capabilities = CapabilityShowcase().list_capabilities()

        presentation = PresentationEngine().answer(topic)

        knowledge = KnowledgePresenter().explain(topic)

        return {

            "status": "context_ready",

            "topic": topic,

            "trust": trust,

            "document": validation,

            "presentation": presentation,

            "knowledge": knowledge,

            "capabilities": capabilities

        }

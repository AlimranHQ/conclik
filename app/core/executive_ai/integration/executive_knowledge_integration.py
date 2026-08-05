from app.core.knowledge_service.knowledge_service import KnowledgeService
from app.core.executive_ai.synthesis.knowledge_synthesizer import KnowledgeSynthesizer


class ExecutiveKnowledgeIntegration:

    def integrate(self, question):

        knowledge_status = KnowledgeService().status()

        synthesized = KnowledgeSynthesizer().synthesize()

        return {

            "status": "integration_ready",

            "question": question,

            "knowledge_service": knowledge_status,

            "synthesis": synthesized

        }

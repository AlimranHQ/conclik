from app.core.executive_ai.integration.executive_knowledge_integration import ExecutiveKnowledgeIntegration


class ExecutiveBriefGenerator:

    def generate(self, question):

        integration = ExecutiveKnowledgeIntegration().integrate(question)

        synthesis = integration["synthesis"]["sections"]

        return {

            "status": "executive_brief_ready",

            "title": question,

            "sections": synthesis,

            "confidence": 100,

            "evidence": [

                section

                for section in synthesis.keys()

            ],

            "source": "Conclik Executive Knowledge Intelligence"

        }

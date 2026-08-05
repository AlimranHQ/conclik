from app.core.executive_ai.intent.intent_analyzer import IntentAnalyzer
from app.core.executive_ai.evidence.evidence_collector import EvidenceCollector
from app.core.executive_ai.search.semantic_search import SemanticSearch
from app.core.executive_ai.context.context_builder import ExecutiveContextBuilder
from app.core.executive_ai.composer.response_composer import ExecutiveResponseComposer


class ExecutiveAI:

    def answer(self, question):

        intent = IntentAnalyzer().analyze(question)

        semantic = SemanticSearch().search(question)

        topic = semantic["topic"]

        EvidenceCollector().collect(intent["intent"])

        context = ExecutiveContextBuilder().build(topic)

        response = ExecutiveResponseComposer().compose(context)

        return {
            "status": "executive_answer_ready",
            "question": question,
            "intent": intent,
            "semantic": semantic,
            "response": response
        }

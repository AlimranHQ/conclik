from app.core.self_reflection.self_reflection_engine import SelfReflectionEngine
from app.core.self_reflection.reflection_knowledge_generator import ReflectionKnowledgeGenerator
from app.core.self_reflection.reflection_decision_pipeline import ReflectionDecisionPipeline
from app.core.self_reflection.reflection_memory_integration import ReflectionMemoryIntegration


class SelfReflectionOrchestrator:

    def __init__(self):
        self.reflection = SelfReflectionEngine()
        self.knowledge = ReflectionKnowledgeGenerator()
        self.pipeline = ReflectionDecisionPipeline()
        self.memory = ReflectionMemoryIntegration()

    async def run(self, execution):

        reflection_result = await self.reflection.reflect(execution)

        knowledge_result = await self.knowledge.generate(
            reflection_result["reflection"]
        )

        decision_result = await self.pipeline.evaluate(
            knowledge_result["knowledge"]
        )

        memory_result = await self.memory.integrate(
            reflection_result["reflection"],
            knowledge_result["knowledge"],
            decision_result["decision"]
        )

        return {
            "status": "self_reflection_completed",
            "reflection": reflection_result,
            "knowledge": knowledge_result,
            "decision": decision_result,
            "memory": memory_result
        }

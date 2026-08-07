from app.core.decision_pipeline.adaptive_decision_pipeline import AdaptiveDecisionPipeline
from app.core.persistent_learning_memory.persistent_learning_memory import PersistentLearningMemory


class MemoryDecisionPipeline:

    def __init__(self):
        self.pipeline = AdaptiveDecisionPipeline()
        self.memory = PersistentLearningMemory()


    def run(self):

        result = self.pipeline.run()

        replanning = result["replanning"]["replan"]

        memory = self.memory.remember(
            replanning["goal"],
            replanning["feedback_score"],
            replanning["strategy"]
        )

        return {
            "status": "memory_decision_pipeline_ready",
            "pipeline": result,
            "memory": memory
        }

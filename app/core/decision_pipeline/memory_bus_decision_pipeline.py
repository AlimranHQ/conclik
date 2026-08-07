from app.core.decision_pipeline.experience_decision_pipeline import ExperienceDecisionPipeline
from app.core.enterprise_memory_bus.memory_bus import EnterpriseMemoryBus


class MemoryBusDecisionPipeline:

    def __init__(self):
        self.pipeline = ExperienceDecisionPipeline()
        self.bus = EnterpriseMemoryBus()


    def run(self):

        result = self.pipeline.run()

        memory = result["experience"]["experience"]

        publish = self.bus.publish(
            "ExperienceDecisionPipeline",
            memory
        )

        return {
            "status": "memory_bus_pipeline_ready",
            "pipeline": result,
            "memory_bus": publish
        }

from app.core.decision_pipeline.memory_decision_pipeline import MemoryDecisionPipeline


class ExperienceDecisionPipeline:

    def __init__(self):
        self.pipeline = MemoryDecisionPipeline()


    def run(self):

        result = self.pipeline.run()

        memory = result["memory"]["memory"]

        experience = {
            "status": "experience_recalled",
            "experience": memory
        }

        return {
            "status": "experience_decision_pipeline_ready",
            "pipeline": result,
            "experience": experience
        }

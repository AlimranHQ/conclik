from app.core.decision_pipeline.memory_bus_decision_pipeline import MemoryBusDecisionPipeline
from app.core.predictive_simulation.simulation.predictive_simulation_engine import PredictiveSimulationEngine


class PredictiveDecisionPipeline:

    def __init__(self):
        self.pipeline = MemoryBusDecisionPipeline()
        self.simulator = PredictiveSimulationEngine()


    def run(self):

        result = self.pipeline.run()

        goal = result["pipeline"]["experience"]["experience"]["goal"]

        simulation = self.simulator.simulate(goal)

        return {
            "status": "predictive_decision_pipeline_ready",
            "pipeline": result,
            "simulation": simulation
        }

from app.core.multi_agent.registry.agent_registry import AgentRegistry
from app.core.multi_agent.coordinator.coordinator_agent import CoordinatorAgent
from app.core.multi_agent.bus.agent_communication_bus import AgentCommunicationBus
from app.core.multi_agent.context.shared_context_engine import SharedContextEngine
from app.core.multi_agent.specialist.specialist_agent import SpecialistAgent


class MultiAgentOrchestrator:

    def __init__(self):
        self.registry = AgentRegistry()
        self.coordinator = CoordinatorAgent()
        self.bus = AgentCommunicationBus()
        self.context = SharedContextEngine()
        self.specialist = SpecialistAgent()

    def run(self):

        self.registry.register("Coordinator", "orchestrator")
        self.registry.register("KnowledgeAgent", "knowledge")

        self.context.update(
            "task",
            "Analyze Enterprise AI Report"
        )

        task = self.context.get("task")["value"]

        assignment = self.coordinator.assign(
            task,
            "KnowledgeAgent"
        )

        message = self.bus.send(
            "Coordinator",
            "KnowledgeAgent",
            task
        )

        execution = self.specialist.execute(
            "knowledge",
            task
        )

        return {
            "status": "multi_agent_ready",
            "assignment": assignment,
            "message": message,
            "execution": execution
        }

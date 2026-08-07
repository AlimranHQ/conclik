from app.core.goal_execution.registry.goal_registry import GoalRegistry
from app.core.goal_execution.planning.goal_decomposition_engine import GoalDecompositionEngine
from app.core.general_intelligence.fusion.intelligence_fusion_engine import IntelligenceFusionEngine
from app.core.task_execution.executor.dynamic_task_executor import DynamicTaskExecutor


class EnterpriseDecisionPipeline:

    def __init__(self):
        self.registry = GoalRegistry()
        self.planner = GoalDecompositionEngine()
        self.fusion = IntelligenceFusionEngine()
        self.executor = DynamicTaskExecutor()


    def run(self):

        goal = self.registry.register(
            "EnterpriseAGIDecision",
            "decision_goal"
        )

        plan = self.planner.decompose(
            "EnterpriseAGIDecision",
            [
                "Analyze Context",
                "Fuse Intelligence",
                "Execute Decision"
            ]
        )

        fusion = self.fusion.fuse(
            "EnterpriseAGICore",
            [
                "Cognitive Intelligence",
                "Conscious Intelligence",
                "Self-Aware Intelligence",
                "Reflective Intelligence",
                "Evolutionary Intelligence",
                "Emergent Intelligence",
                "Unified Intelligence"
            ]
        )

        executions = []

        for task in plan["plan"]["tasks"]:
            result = self.executor.execute(
                "EnterpriseAGIDecision",
                task
            )
            executions.append(result["result"])

        return {
            "status": "enterprise_decision_pipeline_ready",
            "goal": goal,
            "plan": plan,
            "fusion": fusion,
            "executions": executions,
            "count": len(executions)
        }

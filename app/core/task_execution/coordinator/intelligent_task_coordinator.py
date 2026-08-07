from app.core.goal_execution.registry.goal_registry import GoalRegistry
from app.core.goal_execution.planning.goal_decomposition_engine import GoalDecompositionEngine
from app.core.task_execution.executor.dynamic_task_executor import DynamicTaskExecutor


class IntelligentTaskCoordinator:

    def __init__(self):
        self.registry = GoalRegistry()
        self.planner = GoalDecompositionEngine()
        self.executor = DynamicTaskExecutor()


    def run(self):

        self.registry.register(
            "EnterpriseAutonomousExecution",
            "agi_goal"
        )

        plan = self.planner.decompose(
            "EnterpriseAutonomousExecution",
            [
                "Analyze Goal",
                "Create Strategy",
                "Generate Tasks"
            ]
        )

        results = []

        for task in plan["plan"]["tasks"]:
            execution = self.executor.execute(
                "EnterpriseAutonomousExecution",
                task
            )
            results.append(execution["result"])

        return {
            "status": "intelligent_task_coordination_completed",
            "executions": results,
            "count": len(results)
        }

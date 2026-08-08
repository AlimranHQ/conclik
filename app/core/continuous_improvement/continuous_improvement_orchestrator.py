from app.core.continuous_improvement.continuous_improvement_engine import (
    ContinuousImprovementEngine,
)
from app.core.continuous_improvement.improvement_gap_analyzer import (
    ImprovementGapAnalyzer,
)
from app.core.continuous_improvement.improvement_action_planner import (
    ImprovementActionPlanner,
)
from app.core.continuous_improvement.improvement_action_executor import (
    ImprovementActionExecutor,
)
from app.core.continuous_improvement.improvement_verification_engine import (
    ImprovementVerificationEngine,
)


class ContinuousImprovementOrchestrator:

    async def run(self, context=None):

        context = context or {}

        improvement_engine = ContinuousImprovementEngine()
        gap_analyzer = ImprovementGapAnalyzer()
        action_planner = ImprovementActionPlanner()
        action_executor = ImprovementActionExecutor()
        verifier = ImprovementVerificationEngine()

        improvement = await improvement_engine.improve(context)

        signals = improvement["improvement"]["signals"]

        gap_result = await gap_analyzer.analyze({
            "feedback_score": signals["feedback"],
            "learning_score": signals["learning"],
            "optimization_score": signals["optimization"],
            "execution_score": signals["execution"],
            "strategy_score": signals["strategy"],
        })

        gap_analysis = gap_result["analysis"]

        plan = await action_planner.plan({
            "gaps": gap_analysis["gaps"],
        })

        action_plan = plan["plan"]

        execution = await action_executor.execute({
            "target_area": action_plan["target_area"],
            "primary_action": action_plan["primary_action"],
            "priority": action_plan["priority"],
            "gap": action_plan["gap"],
        })

        verification = await verifier.verify({
            "before_score": signals["execution"],
            "improvement": action_plan["gap"],
        })

        return {
            "status": "continuous_improvement_completed",
            "improvement": improvement,
            "gaps": gap_result,
            "plan": plan,
            "execution": execution,
            "verification": verification,
        }

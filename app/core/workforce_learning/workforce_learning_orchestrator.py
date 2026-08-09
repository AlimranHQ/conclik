from app.core.workforce_learning.workforce_learning_engine import (
    WorkforceLearningEngine,
)
from app.core.workforce_learning.workforce_learning_pattern_analyzer import (
    WorkforceLearningPatternAnalyzer,
)
from app.core.workforce_learning.workforce_learning_strategy_engine import (
    WorkforceLearningStrategyEngine,
)
from app.core.workforce_learning.workforce_learning_decision_engine import (
    WorkforceLearningDecisionEngine,
)


class WorkforceLearningOrchestrator:

    async def run(self, workforce):
        learning_engine = WorkforceLearningEngine()
        pattern_analyzer = WorkforceLearningPatternAnalyzer()
        strategy_engine = WorkforceLearningStrategyEngine()
        decision_engine = WorkforceLearningDecisionEngine()

        learning_result = await learning_engine.learn(workforce)

        signals = {
            "performance_score": workforce.get(
                "performance_score", 0
            ),
            "reliability_score": workforce.get(
                "reliability_score", 0
            ),
            "coordination_score": workforce.get(
                "coordination_score", 0
            ),
            "optimization_score": workforce.get(
                "optimization_score", 0
            ),
        }

        analysis_result = await pattern_analyzer.analyze(
            signals
        )

        strategy_result = await strategy_engine.select(
            analysis_result["analysis"]
        )

        decision_result = await decision_engine.decide(
            learning_result["learning"],
            analysis_result["analysis"],
            strategy_result["strategy"],
        )

        return {
            "status": "workforce_learning_completed",
            "learning": learning_result,
            "analysis": analysis_result,
            "strategy": strategy_result,
            "decision": decision_result,
        }

from app.core.cognitive_optimization.cognitive_optimization_engine import (
    CognitiveOptimizationEngine,
)
from app.core.cognitive_optimization.strategy_optimizer import (
    StrategyOptimizer,
)
from app.core.cognitive_optimization.confidence_calibrator import (
    ConfidenceCalibrator,
)
from app.core.cognitive_optimization.decision_policy_optimizer import (
    DecisionPolicyOptimizer,
)


class CognitiveOptimizationOrchestrator:

    def __init__(self):
        self.engine = CognitiveOptimizationEngine()
        self.strategy_optimizer = StrategyOptimizer()
        self.calibrator = ConfidenceCalibrator()
        self.policy_optimizer = DecisionPolicyOptimizer()

    async def run(self, context):

        reflection = context.get("reflection", {})
        strategy_context = context.get("strategies", [])
        memory = context.get("memory", {})

        optimization = await self.engine.optimize(
            {
                "reflection": reflection,
                "strategy": context.get(
                    "strategy",
                    {}
                ),
                "memory": memory,
            }
        )

        strategy_result = await self.strategy_optimizer.optimize(
            strategy_context
        )

        selected_strategy = strategy_result[
            "selected_strategy"
        ]

        confidence_result = await self.calibrator.calibrate(
            reflection_score=reflection.get("score", 0),
            strategy_score=selected_strategy.get("score", 0),
            memory_confidence=memory.get("confidence", 0),
        )

        policy_result = await self.policy_optimizer.optimize(
            recommendation=optimization[
                "optimization"
            ]["recommendation"],
            confidence=confidence_result[
                "confidence"
            ],
            selected_strategy=selected_strategy,
        )

        return {
            "status": "cognitive_optimization_completed",
            "optimization": optimization,
            "strategy": strategy_result,
            "confidence": confidence_result,
            "policy": policy_result,
        }

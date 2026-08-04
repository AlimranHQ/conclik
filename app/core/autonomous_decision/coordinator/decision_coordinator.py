"""
Conclik Autonomous Decision Coordinator V1
"""

from app.core.autonomous_decision.decision_engine import (
    decision_engine,
)

from app.core.autonomous_decision.rules.rule_engine import (
    rule_engine,
)

from app.core.autonomous_decision.strategy.strategy_selector import (
    strategy_selector,
)

from app.core.autonomous_decision.action.action_resolver import (
    action_resolver,
)


class DecisionCoordinator:

    async def run(self, intelligence):

        decision = await decision_engine.run(
            intelligence
        )

        rules = await rule_engine.run(
            {
                "status": intelligence.get(
                    "status",
                    "unknown",
                ),
                "score": intelligence.get(
                    "score",
                    100,
                ),
            }
        )

        strategy = await strategy_selector.run(
            {
                "decision": rules["decision"],
            }
        )

        action = await action_resolver.run(
            strategy
        )

        return {
            "status": "decision_completed",
            "decision": decision,
            "rules": rules,
            "strategy": strategy,
            "action": action,
        }


decision_coordinator = DecisionCoordinator()

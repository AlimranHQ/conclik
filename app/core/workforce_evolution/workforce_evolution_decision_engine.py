class WorkforceEvolutionDecisionEngine:

    async def decide(self, evolution, analysis, strategy):
        evolution_score = evolution.get(
            "evolution_score", 0
        )

        capability_score = analysis.get(
            "capability_score", 0
        )

        selected_strategy = strategy.get(
            "selected_strategy", {}
        )

        strategy_score = selected_strategy.get(
            "evolution_score", 0
        )

        decision_score = round(
            (
                evolution_score
                + capability_score
                + strategy_score
            ) / 3,
            2,
        )

        if decision_score >= 95:
            action = "authorize_workforce_evolution"
            status = "evolution_authorized"
            priority = "low"
        elif decision_score >= 85:
            action = "execute_guided_workforce_evolution"
            status = "evolution_monitored"
            priority = "medium"
        else:
            action = "execute_intensive_workforce_evolution"
            status = "evolution_required"
            priority = "high"

        return {
            "status": "workforce_evolution_decision_ready",
            "decision": {
                "score": decision_score,
                "action": action,
                "status": status,
                "priority": priority,
                "evolution_score": evolution_score,
                "capability_score": capability_score,
                "strategy_score": strategy_score,
                "selected_strategy": selected_strategy.get(
                    "name"
                ),
            },
        }

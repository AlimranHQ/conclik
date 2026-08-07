class MetaReasoningDecisionEngine:

    async def decide(
        self,
        meta_reasoning,
        quality,
        selected_strategy,
    ):

        meta_score = meta_reasoning.get("score", 0)
        quality_score = quality.get("score", 0)
        strategy_score = selected_strategy.get(
            "adjusted_score",
            0,
        )

        decision_score = round(
            (
                meta_score * 0.4
                + quality_score * 0.3
                + strategy_score * 0.3
            ),
            2,
        )

        if decision_score >= 90:
            action = "retain_and_optimize"
            priority = "high"

        elif decision_score >= 75:
            action = "refine_reasoning"
            priority = "medium"

        else:
            action = "reassess_reasoning"
            priority = "low"

        return {
            "status": "meta_reasoning_decision_ready",
            "decision": {
                "score": decision_score,
                "action": action,
                "priority": priority,
                "strategy": selected_strategy,
            },
        }

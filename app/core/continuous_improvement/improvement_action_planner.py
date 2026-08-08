class ImprovementActionPlanner:

    async def plan(self, context=None):

        context = context or {}

        gaps = context.get(
            "gaps",
            {
                "feedback": 1.11,
                "learning": 0.33,
                "optimization": 0.68,
                "execution": 2.22,
                "strategy": 0.55,
            },
        )

        largest_gap_area = max(gaps, key=gaps.get)
        largest_gap = gaps[largest_gap_area]

        actions = {
            "execution": "strengthen_execution_pipeline",
            "feedback": "improve_feedback_processing",
            "learning": "increase_learning_adaptation",
            "optimization": "optimize_decision_process",
            "strategy": "refine_strategy_selection",
        }

        primary_action = actions.get(
            largest_gap_area,
            "apply_targeted_improvement",
        )

        if largest_gap >= 2.0:
            priority = "high"
        elif largest_gap >= 1.0:
            priority = "medium"
        else:
            priority = "low"

        return {
            "status": "improvement_action_planned",
            "plan": {
                "target_area": largest_gap_area,
                "gap": largest_gap,
                "priority": priority,
                "primary_action": primary_action,
                "action_count": 1,
                "mode": "targeted_continuous_improvement",
            },
        }

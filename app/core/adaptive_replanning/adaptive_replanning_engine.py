class AdaptiveReplanningEngine:

    def __init__(self):
        self.replans = []


    def replan(self, goal, feedback_score):

        if feedback_score >= 80:
            strategy = "continue_current_strategy"
        elif feedback_score >= 50:
            strategy = "optimize_current_strategy"
        else:
            strategy = "generate_new_strategy"

        replan = {
            "goal": goal,
            "feedback_score": feedback_score,
            "strategy": strategy,
            "replanned": True
        }

        self.replans.append(replan)

        return {
            "status": "adaptive_replanning_completed",
            "replan": replan,
            "count": len(self.replans)
        }


    def list_replans(self):

        return {
            "status": "adaptive_replans_available",
            "replans": self.replans,
            "count": len(self.replans)
        }

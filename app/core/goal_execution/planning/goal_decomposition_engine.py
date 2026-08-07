class GoalDecompositionEngine:

    def __init__(self):
        self.plans = []


    def decompose(self, goal, tasks):

        plan = {
            "goal": goal,
            "tasks": tasks,
            "decomposed": True
        }

        self.plans.append(plan)

        return {
            "status": "goal_decomposition_completed",
            "plan": plan,
            "count": len(self.plans)
        }


    def list_plans(self):

        return {
            "status": "goal_plans_available",
            "plans": self.plans,
            "count": len(self.plans)
        }

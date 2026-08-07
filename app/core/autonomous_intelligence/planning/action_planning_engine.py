class ActionPlanningEngine:

    def __init__(self):
        self.plans = []


    def create_plan(self, autonomy, actions):

        plan = {
            "autonomy": autonomy,
            "actions": actions,
            "planned": True
        }

        self.plans.append(plan)

        return {
            "status": "action_plan_created",
            "plan": plan,
            "count": len(self.plans)
        }


    def list_plans(self):

        return {
            "status": "action_plans_available",
            "plans": self.plans,
            "count": len(self.plans)
        }

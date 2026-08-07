class AutonomousPlanningEngine:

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
            "status": "autonomous_plan_created",
            "plan": plan,
            "count": len(self.plans)
        }


    def list_plans(self):

        return {
            "status": "autonomous_plans_available",
            "plans": self.plans,
            "count": len(self.plans)
        }

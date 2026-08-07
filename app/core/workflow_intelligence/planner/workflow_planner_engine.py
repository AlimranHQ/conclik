class WorkflowPlannerEngine:

    def __init__(self):
        self.plans = []


    def create_plan(self, workflow, steps):

        plan = {
            "workflow": workflow,
            "steps": steps,
            "planned": True
        }

        self.plans.append(plan)

        return {
            "status": "workflow_plan_created",
            "plan": plan,
            "count": len(self.plans)
        }


    def list_plans(self):

        return {
            "status": "workflow_plans_available",
            "plans": self.plans,
            "count": len(self.plans)
        }

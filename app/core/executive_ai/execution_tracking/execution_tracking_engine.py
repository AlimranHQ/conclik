from app.core.executive_ai.action_plan.enterprise_action_planner import EnterpriseActionPlanner


class EnterpriseExecutionTrackingEngine:

    def track(self):

        action_plan = EnterpriseActionPlanner().create_plan()

        phases = action_plan["plan"]

        tracking = []

        for item in phases:

            tracking.append({

                "phase": item["phase"],

                "status": "pending",

                "progress": 0,

                "priority": item["priority"],

                "next_action": item["action"]

            })


        return {

            "status": "execution_tracking_ready",

            "total_phases": len(phases),

            "completed": 0,

            "progress": 0,

            "tracking": tracking

        }

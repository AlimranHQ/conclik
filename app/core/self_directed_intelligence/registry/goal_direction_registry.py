class GoalDirectionRegistry:

    def __init__(self):
        self.goals = {}


    def register(self, name, goal_type):

        self.goals[name] = {
            "type": goal_type,
            "active": True
        }

        return {
            "status": "goal_registered",
            "goal": name,
            "type": goal_type,
            "count": len(self.goals)
        }


    def list_goals(self):

        return {
            "status": "goals_available",
            "goals": self.goals,
            "count": len(self.goals)
        }

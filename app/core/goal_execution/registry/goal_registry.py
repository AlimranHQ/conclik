class GoalRegistry:

    def __init__(self):
        self.goals = {}


    def register(self, goal, goal_type):

        self.goals[goal] = {
            "type": goal_type,
            "active": True
        }

        return {
            "status": "goal_registered",
            "goal": goal,
            "type": goal_type,
            "count": len(self.goals)
        }


    def list_goals(self):

        return {
            "status": "goals_available",
            "goals": self.goals,
            "count": len(self.goals)
        }

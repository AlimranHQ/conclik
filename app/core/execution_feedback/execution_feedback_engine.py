class ExecutionFeedbackEngine:

    def __init__(self):
        self.feedback_history = []


    def record_feedback(self, goal, task, result):

        feedback = {
            "goal": goal,
            "task": task,
            "result": result,
            "success": result == "completed",
            "score": 100 if result == "completed" else 0
        }

        self.feedback_history.append(feedback)

        return {
            "status": "execution_feedback_recorded",
            "feedback": feedback,
            "count": len(self.feedback_history)
        }


    def get_feedback_history(self):

        return {
            "status": "execution_feedback_available",
            "history": self.feedback_history,
            "count": len(self.feedback_history)
        }

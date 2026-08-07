from app.core.persistent_learning_memory.persistent_learning_memory import PersistentLearningMemory

class ExperienceRecallEngine:

    def __init__(self):
        self.memory = PersistentLearningMemory()

    def recall_best_strategy(self, goal):

        memories = self.memory.recall()["memories"]

        for memory in reversed(memories):
            if memory["goal"] == goal:
                return {
                    "status": "experience_recalled",
                    "experience": memory
                }

        return {
            "status": "experience_not_found",
            "experience": None
        }

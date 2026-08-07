class PersistentLearningMemory:

    def __init__(self):
        self.memories = []


    def remember(self, goal, score, strategy):

        memory = {
            "goal": goal,
            "score": score,
            "strategy": strategy,
            "stored": True
        }

        self.memories.append(memory)

        return {
            "status": "persistent_memory_updated",
            "memory": memory,
            "count": len(self.memories)
        }


    def recall(self):

        return {
            "status": "persistent_memories_available",
            "memories": self.memories,
            "count": len(self.memories)
        }

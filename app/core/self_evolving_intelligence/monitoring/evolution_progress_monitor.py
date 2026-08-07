class EvolutionProgressMonitor:

    def __init__(self):
        self.progress = []


    def update(self, evolution, state):

        record = {
            "evolution": evolution,
            "state": state,
            "evolved": state == "completed"
        }

        self.progress.append(record)

        return {
            "status": "evolution_progress_updated",
            "progress": record,
            "count": len(self.progress)
        }


    def list_progress(self):

        return {
            "status": "evolution_progress_available",
            "progress": self.progress,
            "count": len(self.progress)
        }

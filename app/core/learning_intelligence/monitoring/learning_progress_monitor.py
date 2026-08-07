class LearningProgressMonitor:

    def __init__(self):
        self.progress = []


    def update(self, learning, status):

        record = {
            "learning": learning,
            "status": status,
            "completed": status == "completed"
        }

        self.progress.append(record)

        return {
            "status": "learning_progress_updated",
            "progress": record,
            "count": len(self.progress)
        }


    def list_progress(self):

        return {
            "status": "learning_progress_available",
            "progress": self.progress,
            "count": len(self.progress)
        }

class ExecutionQueueEngine:

    def __init__(self):
        self.queue = []


    def enqueue(self, execution, priority):

        item = {
            "execution": execution,
            "priority": priority,
            "queued": True
        }

        self.queue.append(item)

        return {
            "status": "execution_queued",
            "item": item,
            "count": len(self.queue)
        }


    def list_queue(self):

        return {
            "status": "queue_available",
            "queue": self.queue,
            "count": len(self.queue)
        }

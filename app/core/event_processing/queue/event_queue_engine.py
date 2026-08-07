class EventQueueEngine:

    def __init__(self):
        self.queue = []


    def enqueue(self, event, priority):

        item = {
            "event": event,
            "priority": priority,
            "queued": True
        }

        self.queue.append(item)

        return {
            "status": "event_queued",
            "item": item,
            "count": len(self.queue)
        }


    def list_queue(self):

        return {
            "status": "event_queue_available",
            "queue": self.queue,
            "count": len(self.queue)
        }

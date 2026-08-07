class EnterpriseMemoryBus:

    def __init__(self):
        self.memory = []


    def publish(self, source, data):

        event = {
            "source": source,
            "data": data,
            "stored": True
        }

        self.memory.append(event)

        return {
            "status": "memory_event_published",
            "event": event,
            "count": len(self.memory)
        }


    def read_all(self):

        return {
            "status": "memory_events_available",
            "events": self.memory,
            "count": len(self.memory)
        }

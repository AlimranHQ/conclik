class EventRegistry:

    def __init__(self):
        self.events = {}


    def register(self, name, event_type):

        self.events[name] = {
            "type": event_type,
            "active": True
        }

        return {
            "status": "event_registered",
            "event": name,
            "type": event_type,
            "count": len(self.events)
        }


    def list_events(self):

        return {
            "status": "events_available",
            "events": self.events,
            "count": len(self.events)
        }

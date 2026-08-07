class AwarenessEngine:

    def __init__(self):
        self.awareness = []


    def observe(self, context, objective):

        record = {
            "context": context,
            "objective": objective,
            "aware": True
        }

        self.awareness.append(record)

        return {
            "status": "awareness_created",
            "awareness": record,
            "count": len(self.awareness)
        }


    def list_awareness(self):

        return {
            "status": "awareness_available",
            "awareness": self.awareness,
            "count": len(self.awareness)
        }

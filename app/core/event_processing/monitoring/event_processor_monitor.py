class EventProcessorMonitor:

    def __init__(self):
        self.records = []


    def update(self, event, status):

        record = {
            "event": event,
            "status": status,
            "processed": status == "completed"
        }

        self.records.append(record)

        return {
            "status": "event_processing_updated",
            "record": record,
            "count": len(self.records)
        }


    def list_records(self):

        return {
            "status": "event_processing_available",
            "records": self.records,
            "count": len(self.records)
        }

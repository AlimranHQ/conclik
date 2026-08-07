class ResourceMonitor:

    def __init__(self):
        self.records = []


    def monitor(self, resource, status):

        record = {
            "resource": resource,
            "status": status,
            "healthy": status == "active"
        }

        self.records.append(record)

        return {
            "status": "resource_monitored",
            "record": record,
            "count": len(self.records)
        }


    def list_records(self):

        return {
            "status": "resource_monitoring_available",
            "records": self.records,
            "count": len(self.records)
        }

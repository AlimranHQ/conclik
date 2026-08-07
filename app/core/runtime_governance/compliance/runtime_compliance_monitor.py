class RuntimeComplianceMonitor:

    def __init__(self):
        self.records = []

    def check(self, component, status):

        record = {
            "component": component,
            "status": status,
            "compliant": status == "active"
        }

        self.records.append(record)

        return {
            "status": "compliance_checked",
            "record": record,
            "count": len(self.records)
        }


    def list_records(self):

        return {
            "status": "compliance_records_available",
            "records": self.records,
            "count": len(self.records)
        }

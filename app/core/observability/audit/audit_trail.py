class AuditTrail:

    def __init__(self):
        self.records = []

    def record(self, user, action, resource):

        entry = {
            "user": user,
            "action": action,
            "resource": resource
        }

        self.records.append(entry)

        return {
            "status": "audit_record_created",
            "entry": entry,
            "count": len(self.records)
        }

    def list_records(self):

        return {
            "status": "audit_records_available",
            "records": self.records,
            "count": len(self.records)
        }

class ReminderEngine:

    def create(self, event, minutes_before):

        return {
            "status": "reminder_created",
            "event": event,
            "minutes_before": minutes_before,
            "enabled": True
        }

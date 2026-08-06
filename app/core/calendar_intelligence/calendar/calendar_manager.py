class CalendarManager:

    def __init__(self):
        self.calendars = {}

    def open(self, calendar):

        self.calendars[calendar] = {
            "name": calendar,
            "events": []
        }

        return {
            "status": "calendar_opened",
            "calendar": calendar
        }

    def add_event(self, calendar, event):

        if calendar in self.calendars:
            self.calendars[calendar]["events"].append(event)

        return {
            "status": "event_added"
        }

    def info(self, calendar):

        return {
            "status": "calendar_ready",
            "calendar": self.calendars.get(calendar)
        }

class CalendarLoader:

    def __init__(self):
        self.calendars = []

    def load(self, filename):

        self.calendars.append(filename)

        return {
            "status": "calendar_loaded",
            "file": filename
        }

    def list(self):

        return {
            "status": "calendar_loader_ready",
            "files": self.calendars
        }

class EventAnalyzer:

    def analyze(self, title, location, attendees):

        return {
            "status": "event_analyzed",
            "title": title,
            "location": location,
            "attendees": attendees,
            "meeting": attendees > 1
        }

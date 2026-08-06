from app.core.calendar_intelligence.loader.calendar_loader import CalendarLoader

loader = CalendarLoader()

loader.load("enterprise_calendar.ics")

result = loader.list()

print(result)

assert result["status"] == "calendar_loader_ready"
assert "enterprise_calendar.ics" in result["files"]

print("PASS | Calendar Loader Foundation")

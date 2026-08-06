from app.core.calendar_intelligence.calendar.calendar_manager import CalendarManager

manager = CalendarManager()

manager.open("Work")
manager.add_event("Work", "Enterprise AI Weekly Meeting")

result = manager.info("Work")

print(result)

assert result["status"] == "calendar_ready"
assert "Enterprise AI Weekly Meeting" in result["calendar"]["events"]

print("PASS | Calendar Manager")

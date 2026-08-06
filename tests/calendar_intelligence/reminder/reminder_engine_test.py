from app.core.calendar_intelligence.reminder.reminder_engine import ReminderEngine

engine = ReminderEngine()

result = engine.create(
    "Enterprise AI Weekly Meeting",
    30
)

print(result)

assert result["status"] == "reminder_created"
assert result["enabled"] is True

print("PASS | Reminder Engine")

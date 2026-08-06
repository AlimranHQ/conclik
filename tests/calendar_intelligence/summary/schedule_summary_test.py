from app.core.calendar_intelligence.summary.schedule_summary import ScheduleSummary

engine = ScheduleSummary()

result = engine.generate(
    "Work",
    12
)

print(result)

assert result["status"] == "schedule_summary_generated"
assert result["ai"] is True

print("PASS | AI Schedule Summary")

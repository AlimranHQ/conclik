from app.core.calendar_intelligence.orchestrator.calendar_orchestrator import CalendarOrchestrator

engine = CalendarOrchestrator()

result = engine.execute(
    "enterprise_admin",
    "enterprise_calendar.ics"
)

print(result)

assert result["status"] == "calendar_intelligence_ready"

print("PASS | Calendar Intelligence Orchestrator")

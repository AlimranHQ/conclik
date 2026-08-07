from app.core.workflow_automation.event.event_automation_engine import EventAutomationEngine

engine = EventAutomationEngine()

result = engine.process(
    "email_received",
    "Enterprise Morning Workflow"
)

print(result)

assert result["status"] == "event_processed"
assert result["triggered"] is True

print("PASS | Event Automation Engine")

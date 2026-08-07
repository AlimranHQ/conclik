from app.core.event_processing.registry.event_registry import EventRegistry

registry = EventRegistry()

registry.register(
    "EmailReceived",
    "system_event"
)

registry.register(
    "WorkflowCompleted",
    "runtime_event"
)

result = registry.list_events()

print(result)

assert result["status"] == "events_available"
assert result["count"] == 2

print("PASS | Event Registry Foundation")

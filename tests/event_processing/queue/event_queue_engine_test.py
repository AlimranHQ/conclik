from app.core.event_processing.queue.event_queue_engine import EventQueueEngine

engine = EventQueueEngine()

engine.enqueue(
    "EmailReceived",
    "high"
)

engine.enqueue(
    "WorkflowCompleted",
    "normal"
)

result = engine.list_queue()

print(result)

assert result["status"] == "event_queue_available"
assert result["count"] == 2

print("PASS | Event Queue Engine Foundation")

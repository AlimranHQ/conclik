from app.core.event_processing.monitoring.event_processor_monitor import EventProcessorMonitor

monitor = EventProcessorMonitor()

monitor.update(
    "EmailReceived",
    "completed"
)

result = monitor.list_records()

print(result)

assert result["status"] == "event_processing_available"
assert result["records"][0]["processed"] is True

print("PASS | Event Processor Monitor Foundation")

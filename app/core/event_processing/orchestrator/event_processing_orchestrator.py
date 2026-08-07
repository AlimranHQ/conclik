from app.core.event_processing.registry.event_registry import EventRegistry
from app.core.event_processing.queue.event_queue_engine import EventQueueEngine
from app.core.event_processing.monitoring.event_processor_monitor import EventProcessorMonitor


class EventProcessingOrchestrator:

    def __init__(self):

        self.registry = EventRegistry()
        self.queue = EventQueueEngine()
        self.monitor = EventProcessorMonitor()


    def run(self):

        registered = self.registry.register(
            "EmailReceived",
            "system_event"
        )

        queued = self.queue.enqueue(
            "EmailReceived",
            "high"
        )

        processed = self.monitor.update(
            "EmailReceived",
            "completed"
        )

        return {
            "status": "event_processing_ready",
            "registry": registered,
            "queue": queued,
            "processing": processed
        }

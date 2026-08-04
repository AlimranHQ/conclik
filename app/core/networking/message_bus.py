from typing import Dict, List, Any


class MessageBus:
    def __init__(self):
        self._queues: Dict[str, List[Any]] = {}

    def create_channel(self, channel: str) -> None:
        if channel not in self._queues:
            self._queues[channel] = []

    def publish(self, channel: str, message: Any) -> None:
        if channel not in self._queues:
            self.create_channel(channel)

        self._queues[channel].append(message)

    def consume(self, channel: str):
        if channel not in self._queues:
            return None

        if not self._queues[channel]:
            return None

        return self._queues[channel].pop(0)

    def peek(self, channel: str):
        if channel not in self._queues:
            return []

        return list(self._queues[channel])

    def status(self):
        return {
            "channels": len(self._queues),
            "messages": sum(
                len(queue)
                for queue in self._queues.values()
            ),
        }

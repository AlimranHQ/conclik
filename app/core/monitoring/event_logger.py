from typing import List, Dict


class EventLogger:
    def __init__(self):
        self._events: List[Dict[str, str]] = []

    def log(self, event: str, source: str, level: str = "info") -> None:
        self._events.append({
            "event": event,
            "source": source,
            "level": level,
        })

    def get_events(self) -> List[Dict[str, str]]:
        return list(self._events)

    def count(self) -> int:
        return len(self._events)

    def status(self):
        return {
            "events": len(self._events),
        }

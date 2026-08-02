import asyncio
from typing import Dict, List, Callable, Any
from dataclasses import dataclass, field

@dataclass
class EventDispatcher:
    _handlers: Dict[str, List[Callable]] = field(default_factory=dict)
    _queue: asyncio.Queue = field(default_factory=asyncio.Queue)
    _is_running: bool = False

    def register(self, event_type: str, handler: Callable):
        """Register a handler for a specific event type."""
        if event_type not in self._handlers:
            self._handlers[event_type] = []
        if handler not in self._handlers[event_type]:
            self._handlers[event_type].append(handler)

    def unregister(self, event_type: str, handler: Callable):
        """Unregister a handler."""
        if event_type in self._handlers and handler in self._handlers[event_type]:
            self._handlers[event_type].remove(handler)

    async def dispatch(self, event_type: str, payload: Dict[str, Any]):
        """Enqueue an event to be dispatched asynchronously."""
        await self._queue.put((event_type, payload))

    async def _process_queue(self):
        """Worker task to process enqueued events."""
        while self._is_running:
            try:
                event_type, payload = await asyncio.wait_for(self._queue.get(), timeout=0.5)
                handlers = self._handlers.get(event_type, [])
                
                tasks = []
                for handler in handlers:
                    if asyncio.iscoroutinefunction(handler):
                        tasks.append(asyncio.create_task(handler(payload)))
                    else:
                        handler(payload)
                
                if tasks:
                    await asyncio.gather(*tasks, return_exceptions=True)
                
                self._queue.task_done()
            except asyncio.TimeoutError:
                continue
            except Exception as e:
                print(f"[Dispatcher Error]: {e}")

    async def start(self):
        """Start the background event dispatch loop."""
        if not self._is_running:
            self._is_running = True
            asyncio.create_task(self._process_queue())

    async def stop(self):
        """Stop processing and wait for remaining tasks."""
        self._is_running = False
        await self._queue.join()

event_dispatcher = EventDispatcher()

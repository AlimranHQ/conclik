import pytest
import asyncio
from app.core.autonomous.event_system.dispatcher import EventDispatcher

@pytest.mark.asyncio
async def test_dispatcher_event_flow():
    dispatcher = EventDispatcher()
    received_data = []

    async def sample_handler(payload):
        received_data.append(payload)

    dispatcher.register("TEST_EVENT", sample_handler)
    await dispatcher.start()
    
    await dispatcher.dispatch("TEST_EVENT", {"status": "success", "step": "10.6"})
    await asyncio.sleep(0.1)
    
    await dispatcher.stop()

    assert len(received_data) == 1
    assert received_data[0]["status"] == "success"
    assert received_data[0]["step"] == "10.6"

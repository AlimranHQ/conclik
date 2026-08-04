from app.core.networking.message_bus import MessageBus


def test_message_bus():
    bus = MessageBus()

    bus.create_channel(
        "runtime_events"
    )

    bus.publish(
        "runtime_events",
        {
            "event": "task_started",
            "task_id": "task_001"
        }
    )

    bus.publish(
        "runtime_events",
        {
            "event": "task_completed",
            "task_id": "task_001"
        }
    )

    messages = bus.peek(
        "runtime_events"
    )

    assert len(messages) == 2

    first = bus.consume(
        "runtime_events"
    )

    assert first["event"] == "task_started"

    second = bus.consume(
        "runtime_events"
    )

    assert second["event"] == "task_completed"

    assert bus.consume(
        "runtime_events"
    ) is None

    status = bus.status()

    assert status["channels"] == 1
    assert status["messages"] == 0

    print("PASS | Message Bus")


if __name__ == "__main__":
    test_message_bus()

from app.core.monitoring.event_logger import EventLogger


def test_event_logger():
    logger = EventLogger()

    logger.log(
        "task_completed",
        "execution_engine"
    )

    logger.log(
        "worker_failed",
        "worker_pool",
        "error"
    )

    events = logger.get_events()

    assert len(events) == 2

    assert events[0]["event"] == "task_completed"
    assert events[0]["source"] == "execution_engine"

    assert events[1]["level"] == "error"

    assert logger.count() == 2

    status = logger.status()

    assert status["events"] == 2

    print("PASS | Event Logger")


if __name__ == "__main__":
    test_event_logger()

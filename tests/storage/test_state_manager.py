from app.core.storage.state_manager import StateManager


def test_state_manager():
    manager = StateManager()

    manager.save_state(
        "execution_engine",
        {
            "status": "running",
            "tasks": 5
        }
    )

    manager.save_state(
        "worker_pool",
        {
            "workers": 3
        }
    )

    assert manager.has_state(
        "execution_engine"
    ) is True

    state = manager.get_state(
        "execution_engine"
    )

    assert state["status"] == "running"
    assert state["tasks"] == 5

    manager.update_state(
        "execution_engine",
        "tasks",
        10
    )

    assert manager.get_state(
        "execution_engine"
    )["tasks"] == 10

    assert manager.get_state(
        "unknown"
    ) is None

    manager.remove_state(
        "worker_pool"
    )

    assert manager.has_state(
        "worker_pool"
    ) is False

    status = manager.status()

    assert status["managed_components"] == 1

    print("PASS | State Manager")


if __name__ == "__main__":
    test_state_manager()

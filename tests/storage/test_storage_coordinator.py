from app.core.storage.storage_coordinator import StorageCoordinator


def test_storage_coordinator():
    storage = StorageCoordinator()

    storage.save_data(
        "runtime_status",
        "active"
    )

    assert storage.get_data(
        "runtime_status"
    ) == "active"

    storage.insert_record(
        "tasks",
        "task_001",
        {
            "status": "completed"
        }
    )

    assert storage.get_record(
        "tasks",
        "task_001"
    )["status"] == "completed"

    storage.save_state(
        "execution_engine",
        {
            "running": True
        }
    )

    assert storage.get_state(
        "execution_engine"
    )["running"] is True

    storage.set_policy(
        "backup_enabled",
        True
    )

    assert storage.get_policy(
        "backup_enabled"
    ) is True

    status = storage.status()

    assert status["storage_engine"]["stored_items"] == 1
    assert status["data_store"]["records"] == 1
    assert status["state_manager"]["managed_components"] == 1
    assert status["policies"]["policies_count"] == 1

    print("PASS | Storage Coordinator")


if __name__ == "__main__":
    test_storage_coordinator()

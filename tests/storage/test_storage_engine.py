from app.core.storage.storage_engine import StorageEngine


def test_storage_engine():
    storage = StorageEngine()

    storage.save(
        "task_001",
        {
            "status": "completed",
            "worker": "worker_1"
        }
    )

    storage.save(
        "config",
        {
            "mode": "production"
        }
    )

    assert storage.exists("task_001") is True

    task = storage.get("task_001")

    assert task["status"] == "completed"
    assert task["worker"] == "worker_1"

    assert storage.get("unknown") is None

    storage.delete("config")

    assert storage.exists("config") is False

    data = storage.all_data()

    assert len(data) == 1

    status = storage.status()

    assert status["stored_items"] == 1

    print("PASS | Storage Engine")


if __name__ == "__main__":
    test_storage_engine()

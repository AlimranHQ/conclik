from app.core.storage.data_store import DataStore


def test_data_store():
    store = DataStore()

    store.create_collection(
        "tasks"
    )

    store.insert(
        "tasks",
        "task_001",
        {
            "status": "completed",
            "priority": "high"
        }
    )

    store.insert(
        "tasks",
        "task_002",
        {
            "status": "running",
            "priority": "normal"
        }
    )

    assert store.get(
        "tasks",
        "task_001"
    )["status"] == "completed"

    assert store.get(
        "tasks",
        "unknown"
    ) is None

    records = store.list_collection(
        "tasks"
    )

    assert len(records) == 2

    store.delete(
        "tasks",
        "task_002"
    )

    assert len(
        store.list_collection("tasks")
    ) == 1

    status = store.status()

    assert status["collections"] == 1
    assert status["records"] == 1

    print("PASS | Data Store")


if __name__ == "__main__":
    test_data_store()

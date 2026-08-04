from app.core.storage.storage_policy import StoragePolicyManager


def test_storage_policy():
    policy = StoragePolicyManager()

    policy.set_policy(
        "retention_period",
        "30_days"
    )

    policy.set_policy(
        "backup_enabled",
        True
    )

    assert policy.has_policy(
        "retention_period"
    ) is True

    assert policy.get_policy(
        "retention_period"
    ) == "30_days"

    assert policy.get_policy(
        "backup_enabled"
    ) is True

    assert policy.get_policy(
        "unknown_policy"
    ) is None

    policy.remove_policy(
        "backup_enabled"
    )

    assert policy.has_policy(
        "backup_enabled"
    ) is False

    status = policy.status()

    assert status["policies_count"] == 1

    print("PASS | Storage Policy Manager")


if __name__ == "__main__":
    test_storage_policy()

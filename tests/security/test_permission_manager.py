from app.core.security.permission_manager import PermissionManager


def test_permission_manager():
    manager = PermissionManager()

    manager.grant(
        "admin",
        "execute"
    )

    manager.grant(
        "admin",
        "manage_users"
    )

    manager.grant(
        "worker",
        "execute_task"
    )

    assert manager.has_permission(
        "admin",
        "execute"
    ) is True

    assert manager.has_permission(
        "worker",
        "manage_users"
    ) is False

    assert manager.get_permissions(
        "admin"
    ) == [
        "execute",
        "manage_users"
    ]

    manager.revoke(
        "admin",
        "execute"
    )

    assert manager.has_permission(
        "admin",
        "execute"
    ) is False

    status = manager.status()

    assert status["managed_identities"] == 2

    print("PASS | Permission Manager")


if __name__ == "__main__":
    test_permission_manager()

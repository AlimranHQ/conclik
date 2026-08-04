from app.core.security.authorization import AuthorizationManager


def test_authorization():
    authz = AuthorizationManager()

    authz.assign_role(
        "admin",
        "administrator"
    )

    authz.assign_role(
        "admin",
        "security_manager"
    )

    authz.assign_role(
        "service_a",
        "worker"
    )

    assert authz.has_role(
        "admin",
        "administrator"
    ) is True

    assert authz.has_role(
        "admin",
        "worker"
    ) is False

    assert authz.get_roles(
        "service_a"
    ) == ["worker"]

    authz.remove_role(
        "admin",
        "security_manager"
    )

    assert authz.get_roles(
        "admin"
    ) == ["administrator"]

    status = authz.status()

    assert status["managed_identities"] == 2

    print("PASS | Authorization Manager")


if __name__ == "__main__":
    test_authorization()

from app.core.security.security_coordinator import SecurityCoordinator


def test_security_coordinator():
    security = SecurityCoordinator()

    security.authentication.register(
        "admin",
        "secure_key"
    )

    security.authorization.assign_role(
        "admin",
        "administrator"
    )

    security.permissions.grant(
        "admin",
        "execute"
    )

    security.policies.set_policy(
        "execution_access",
        "allowed"
    )

    assert security.authenticate(
        "admin",
        "secure_key"
    ) is True

    assert security.has_role(
        "admin",
        "administrator"
    ) is True

    assert security.has_permission(
        "admin",
        "execute"
    ) is True

    assert security.check_policy(
        "execution_access"
    ) == "allowed"

    status = security.status()

    assert status["authentication"]["registered_identities"] == 1
    assert status["authorization"]["managed_identities"] == 1
    assert status["permissions"]["managed_identities"] == 1
    assert status["policies"]["policies_count"] == 1

    print("PASS | Security Coordinator")


if __name__ == "__main__":
    test_security_coordinator()

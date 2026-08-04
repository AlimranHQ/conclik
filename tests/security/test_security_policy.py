from app.core.security.security_policy import SecurityPolicyManager


def test_security_policy():
    policy = SecurityPolicyManager()

    policy.set_policy(
        "execution_access",
        "allowed"
    )

    policy.set_policy(
        "admin_approval_required",
        True
    )

    assert policy.has_policy(
        "execution_access"
    ) is True

    assert policy.get_policy(
        "execution_access"
    ) == "allowed"

    assert policy.get_policy(
        "admin_approval_required"
    ) is True

    assert policy.get_policy(
        "unknown_policy"
    ) is None

    policy.remove_policy(
        "admin_approval_required"
    )

    assert policy.has_policy(
        "admin_approval_required"
    ) is False

    status = policy.status()

    assert status["policies_count"] == 1

    print("PASS | Security Policy Manager")


if __name__ == "__main__":
    test_security_policy()

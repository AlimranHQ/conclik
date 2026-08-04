from app.core.networking.network_policy import NetworkPolicyManager


def test_network_policy():
    policy = NetworkPolicyManager()

    policy.set_policy(
        "allow_internal_nodes",
        True
    )

    policy.set_policy(
        "max_connections",
        100
    )

    assert policy.has_policy(
        "allow_internal_nodes"
    ) is True

    assert policy.get_policy(
        "allow_internal_nodes"
    ) is True

    assert policy.get_policy(
        "max_connections"
    ) == 100

    assert policy.get_policy(
        "unknown_policy"
    ) is None

    policy.remove_policy(
        "max_connections"
    )

    assert policy.has_policy(
        "max_connections"
    ) is False

    status = policy.status()

    assert status["policies_count"] == 1

    print("PASS | Network Policy Manager")


if __name__ == "__main__":
    test_network_policy()

from app.core.api_gateway.api_policy import APIPolicy


def test_api_policy():
    policy = APIPolicy()

    policy.add_policy(
        "auth_required",
        {
            "enabled": True,
            "role": "user"
        }
    )

    policy.add_policy(
        "rate_limit",
        {
            "requests_per_minute": 60
        }
    )

    assert policy.has_policy("auth_required") is True

    auth = policy.get_policy("auth_required")

    assert auth["enabled"] is True
    assert auth["role"] == "user"

    assert policy.get_policy("unknown") is None

    policy.remove_policy("rate_limit")

    assert policy.has_policy("rate_limit") is False

    status = policy.status()

    assert status["policies"] == 1

    print("PASS | API Policy")


if __name__ == "__main__":
    test_api_policy()

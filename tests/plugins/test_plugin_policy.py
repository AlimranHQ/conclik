from app.core.plugins.plugin_policy import PluginPolicy


def test_plugin_policy():
    policy = PluginPolicy()

    policy.add_policy(
        "trusted_plugins",
        {
            "enabled": True,
            "signature_required": True
        }
    )

    policy.add_policy(
        "sandbox",
        {
            "enabled": True
        }
    )

    assert policy.has_policy("trusted_plugins") is True

    trusted = policy.get_policy("trusted_plugins")

    assert trusted["enabled"] is True
    assert trusted["signature_required"] is True

    assert policy.get_policy("unknown_policy") is None

    policy.remove_policy("sandbox")

    assert policy.has_policy("sandbox") is False

    status = policy.status()

    assert status["policies"] == 1

    print("PASS | Plugin Policy")


if __name__ == "__main__":
    test_plugin_policy()

from app.core.security.authentication import AuthenticationManager


def test_authentication():
    auth = AuthenticationManager()

    auth.register(
        "admin",
        "secure_key"
    )

    auth.register(
        "service_a",
        "service_key"
    )

    assert auth.authenticate(
        "admin",
        "secure_key"
    ) is True

    assert auth.authenticate(
        "admin",
        "wrong_key"
    ) is False

    assert auth.authenticate(
        "unknown",
        "key"
    ) is False

    auth.remove("service_a")

    status = auth.status()

    assert status["registered_identities"] == 1

    print("PASS | Authentication Manager")


if __name__ == "__main__":
    test_authentication()

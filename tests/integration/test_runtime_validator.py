from app.core.integration.runtime_validator import RuntimeValidator


def test_runtime_validator():
    validator = RuntimeValidator()

    validator.set_check("imports", True)
    validator.set_check("startup", True)
    validator.set_check("configuration", False)

    assert validator.get_check("imports") is True
    assert validator.get_check("startup") is True
    assert validator.get_check("configuration") is False
    assert validator.get_check("unknown") is False

    status = validator.status()

    assert status["checks"] == 3
    assert status["valid"] is False

    validator.set_check("configuration", True)

    assert validator.validate() is True

    status = validator.status()

    assert status["valid"] is True

    print("PASS | Runtime Validator")


if __name__ == "__main__":
    test_runtime_validator()

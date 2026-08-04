from app.core.integration.dependency_validator import DependencyValidator


def test_dependency_validator():
    validator = DependencyValidator()

    validator.register(
        "api_gateway",
        [
            "networking",
            "security",
            "ai_services"
        ]
    )

    validator.register(
        "plugins",
        [
            "storage",
            "api_gateway"
        ]
    )

    assert validator.has_component("api_gateway") is True
    assert validator.has_component("plugins") is True
    assert validator.has_component("runtime") is False

    deps = validator.get_dependencies("api_gateway")

    assert "networking" in deps
    assert "security" in deps
    assert "ai_services" in deps

    assert validator.validate() is True

    status = validator.status()

    assert status["components"] == 2
    assert status["valid"] is True

    print("PASS | Dependency Validator")


if __name__ == "__main__":
    test_dependency_validator()

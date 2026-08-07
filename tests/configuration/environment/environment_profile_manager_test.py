from app.core.configuration.environment.environment_profile_manager import EnvironmentProfileManager

manager = EnvironmentProfileManager()

manager.create(
    "production",
    {
        "debug": False,
        "service_runtime": "enabled"
    }
)

result = manager.list_profiles()

print(result)

assert result["status"] == "profiles_available"
assert result["count"] == 1

print("PASS | Environment Profile Manager Foundation")

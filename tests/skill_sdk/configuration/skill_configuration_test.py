from app.core.skill_sdk.configuration.skill_configuration import SkillConfiguration

cfg = SkillConfiguration()

print(cfg.set("graphics", {
    "enabled": True,
    "quality": "high"
}))

result = cfg.get("graphics")

print(result)

assert result["status"] == "configuration_ready"
assert result["settings"]["enabled"] is True
assert result["settings"]["quality"] == "high"

print("PASS | Skill Configuration")

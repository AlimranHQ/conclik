from app.core.capability_framework.runtime.skill_runtime import SkillRuntime

runtime = SkillRuntime()

result = runtime.execute("powerpoint")

print(result)

assert result["status"] == "skill_runtime_ready"
assert result["skill"] == "powerpoint"
assert result["execution"] == "completed"

print("PASS | Skill Runtime")

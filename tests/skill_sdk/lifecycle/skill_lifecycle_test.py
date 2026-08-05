from app.core.skill_sdk.lifecycle.skill_lifecycle import SkillLifecycle

life = SkillLifecycle()

print(life.initialize())
print(life.execute())
print(life.shutdown())

result = life.current_state()

print(result)

assert result["status"] == "lifecycle_ready"
assert result["state"] == "stopped"

print("PASS | Skill Lifecycle")

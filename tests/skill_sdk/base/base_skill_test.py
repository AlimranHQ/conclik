from app.core.skill_sdk.base.base_skill import BaseSkill

skill = BaseSkill("graphics")

ready = skill.initialize()
meta = skill.metadata()

print(ready)
print(meta)

assert ready["status"] == "skill_ready"
assert meta["name"] == "graphics"
assert meta["status"] == "ready"

print("PASS | Base Skill SDK")

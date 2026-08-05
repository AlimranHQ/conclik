from app.core.capability_framework.runtime.secure_skill_runtime import SecureSkillRuntime


runtime = SecureSkillRuntime()

result = runtime.execute(
    "graphics_design",
    "Create AI logo"
)

print(result)

assert result["status"] == "skill_runtime_execution_complete"
assert result["security"]["authorization"]["authorized"] is True

print("PASS | Secure Skill Runtime")

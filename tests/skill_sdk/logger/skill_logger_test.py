from app.core.skill_sdk.logger.skill_logger import SkillLogger

logger = SkillLogger()

print(logger.log("graphics", "generate_logo"))

result = logger.history()

print(result)

assert result["status"] == "logger_ready"
assert result["total_logs"] == 1

print("PASS | Skill Logger")

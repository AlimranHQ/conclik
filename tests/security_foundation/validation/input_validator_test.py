from app.core.security_foundation.validation.input_validator import InputValidator

validator = InputValidator()

result = validator.validate(
    "Create AI logo"
)

print(result)

assert result["status"] == "validation_complete"
assert result["valid"] is True

print("PASS | Input Validation Layer")

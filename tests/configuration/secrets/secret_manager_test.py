from app.core.configuration.secrets.secret_manager import SecretManager

manager = SecretManager()

store = manager.store(
    "OPENAI_API_KEY",
    "enterprise_secret"
)

result = manager.retrieve(
    "OPENAI_API_KEY"
)

print(store)
print(result)

assert store["status"] == "secret_stored"
assert result["available"] is True

print("PASS | Secret Management Foundation")

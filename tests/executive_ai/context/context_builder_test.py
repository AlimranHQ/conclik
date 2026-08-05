from app.core.executive_ai.context.context_builder import ExecutiveContextBuilder

builder = ExecutiveContextBuilder()

result = builder.build("security")

print(result)

assert result["status"] == "context_ready"

print("PASS | Executive Context Builder")

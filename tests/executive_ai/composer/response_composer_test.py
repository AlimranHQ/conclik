from app.core.executive_ai.context.context_builder import ExecutiveContextBuilder
from app.core.executive_ai.composer.response_composer import ExecutiveResponseComposer

context = ExecutiveContextBuilder().build("security")

response = ExecutiveResponseComposer().compose(context)

print(response)

assert response["status"] == "response_ready"

print("PASS | Executive Response Composer")

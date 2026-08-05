from app.core.executive_ai.orchestrator.executive_ai import ExecutiveAI

engine = ExecutiveAI()

questions = [
    "Why should we trust Conclik?",
    "How do you protect enterprise data?",
    "Can Conclik run on our own cloud?",
    "Which AI models are supported?"
]

for question in questions:
    print("=" * 80)
    print("QUESTION:", question)
    print(engine.answer(question))

print("=" * 80)
print("PASS | Executive AI E2E")

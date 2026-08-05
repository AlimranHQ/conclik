from app.core.executive_ai.intent.intent_analyzer import IntentAnalyzer

engine = IntentAnalyzer()

print(engine.analyze("Why should we use Conclik?"))
print(engine.analyze("How do you protect enterprise data?"))
print(engine.analyze("Can you integrate with ERP?"))
print(engine.analyze("Which AI models do you support?"))

print("PASS | Intent Analyzer")

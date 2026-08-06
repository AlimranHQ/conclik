from app.core.calendar_intelligence.event.event_analyzer import EventAnalyzer

analyzer = EventAnalyzer()

result = analyzer.analyze(
    "Enterprise AI Weekly Meeting",
    "Conference Room A",
    8
)

print(result)

assert result["status"] == "event_analyzed"
assert result["meeting"] is True

print("PASS | Event Analyzer")

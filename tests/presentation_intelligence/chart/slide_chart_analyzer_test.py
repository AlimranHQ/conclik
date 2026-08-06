from app.core.presentation_intelligence.chart.slide_chart_analyzer import SlideChartAnalyzer

analyzer = SlideChartAnalyzer()

result = analyzer.analyze(
    "bar",
    30
)

print(result)

assert result["status"] == "slide_chart_analyzed"
assert result["supported"] is True
assert result["data_points"] == 30

print("PASS | Slide Chart Analyzer")

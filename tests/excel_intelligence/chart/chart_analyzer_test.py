from app.core.excel_intelligence.chart.chart_analyzer import ChartAnalyzer

analyzer = ChartAnalyzer()

result = analyzer.analyze(
    "bar",
    25
)

print(result)

assert result["status"] == "chart_analyzed"
assert result["supported"] is True
assert result["data_points"] == 25

print("PASS | Chart Intelligence Foundation")

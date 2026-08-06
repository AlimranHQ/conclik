from app.core.word_intelligence.table.word_table_analyzer import WordTableAnalyzer

analyzer = WordTableAnalyzer()

result = analyzer.analyze(
    "FinancialTable",
    15,
    6
)

print(result)

assert result["status"] == "word_table_analyzed"
assert result["rows"] == 15
assert result["columns"] == 6
assert result["cells"] == 90

print("PASS | Word Table Analyzer")

from app.core.email_intelligence.attachment.attachment_analyzer import AttachmentAnalyzer

analyzer = AttachmentAnalyzer()

result = analyzer.analyze(
    "enterprise_report.pdf",
    "pdf",
    2048
)

print(result)

assert result["status"] == "attachment_analyzed"
assert result["supported"] is True
assert result["filetype"] == "pdf"

print("PASS | Attachment Analyzer")

class ReportGenerator:

    def generate(self, workbook, summary):

        return {
            "status": "report_generated",
            "workbook": workbook,
            "summary": summary,
            "format": "enterprise_ai_report"
        }

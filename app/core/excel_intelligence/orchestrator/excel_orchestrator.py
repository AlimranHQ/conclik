from app.core.excel_intelligence.loader.excel_loader import ExcelLoader
from app.core.excel_intelligence.workbook.workbook_manager import WorkbookManager
from app.core.excel_intelligence.worksheet.worksheet_analyzer import WorksheetAnalyzer
from app.core.excel_intelligence.formula.formula_engine import FormulaEngine
from app.core.excel_intelligence.table.table_analyzer import TableAnalyzer
from app.core.excel_intelligence.chart.chart_analyzer import ChartAnalyzer
from app.core.excel_intelligence.report.report_generator import ReportGenerator
from app.core.excel_intelligence.gateway.excel_api_gateway import ExcelAPIGateway


class ExcelOrchestrator:

    def __init__(self):
        self.loader = ExcelLoader()
        self.workbook = WorkbookManager()
        self.gateway = ExcelAPIGateway()

    def execute(self, user, filename):

        security = self.gateway.execute(user, "analyze")

        if not security["authorized"]:
            return {
                "status": "excel_execution_blocked",
                "security": security
            }

        self.loader.load(filename)
        self.workbook.open(filename)

        return {
            "status": "excel_intelligence_ready",
            "file": filename,
            "security": security
        }

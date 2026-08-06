class WorksheetAnalyzer:

    def analyze(self, sheet_name, rows, columns):

        return {
            "status": "worksheet_analyzed",
            "sheet": sheet_name,
            "rows": rows,
            "columns": columns,
            "cells": rows * columns
        }

class TableAnalyzer:

    def analyze(self, table_name, rows, columns):

        return {
            "status": "table_analyzed",
            "table": table_name,
            "rows": rows,
            "columns": columns,
            "cells": rows * columns
        }

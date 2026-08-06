class ChartAnalyzer:

    def analyze(self, chart_type, data_points):

        return {
            "status": "chart_analyzed",
            "chart_type": chart_type,
            "data_points": data_points,
            "supported": chart_type in [
                "bar",
                "line",
                "pie",
                "scatter"
            ]
        }

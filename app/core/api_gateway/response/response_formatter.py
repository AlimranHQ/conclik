class ResponseFormatter:

    def format(self, data, success=True):

        return {
            "status": "response_formatted",
            "success": success,
            "data": data
        }

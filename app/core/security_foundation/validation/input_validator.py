class InputValidator:

    def validate(self, request):

        if not request or not isinstance(request, str):
            return {
                "status": "validation_failed",
                "valid": False
            }

        return {
            "status": "validation_complete",
            "valid": True,
            "request": request
        }

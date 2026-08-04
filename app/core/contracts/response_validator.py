"""
Conclik Response Validator V1
"""

from typing import Any, Dict

from app.core.contracts.runtime_contract import RuntimeContract


class ResponseValidator:

    def validate(self, response: Dict[str, Any]) -> Dict[str, Any]:

        valid = RuntimeContract.validate(response)

        if valid:
            return {
                "status": "contract_pass",
                "valid": True,
                "response": response,
            }

        return {
            "status": "contract_failed",
            "valid": False,
            "response": response,
        }


response_validator = ResponseValidator()

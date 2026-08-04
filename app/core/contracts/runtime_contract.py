"""
Conclik Runtime Contract V1
"""

from dataclasses import dataclass
from typing import Any, Dict


@dataclass
class RuntimeContract:

    required_fields = [
        "status",
    ]

    @classmethod
    def validate(cls, response: Dict[str, Any]) -> bool:

        if not isinstance(response, dict):
            return False

        for field in cls.required_fields:
            if field not in response:
                return False

        return True

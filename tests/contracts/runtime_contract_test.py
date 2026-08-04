import asyncio

from app.core.contracts.response_validator import response_validator


print("=== Runtime Contract Test ===")


async def main():

    valid_response = {
        "status": "completed",
        "result": "OK",
    }

    invalid_response = {
        "result": "Missing status"
    }

    passed = response_validator.validate(valid_response)
    failed = response_validator.validate(invalid_response)

    print(passed)
    print(failed)

    assert passed["valid"] is True
    assert failed["valid"] is False

    print("PASS | Runtime Contract working")


asyncio.run(main())

from app.core.ai_services.response_processor import ResponseProcessor


def test_response_processor():
    processor = ResponseProcessor()

    result = processor.process(
        {
            "message": "AI response"
        },
        {
            "model": "gpt-4"
        }
    )

    assert result["success"] is True
    assert result["data"]["message"] == "AI response"
    assert result["metadata"]["model"] == "gpt-4"

    error = processor.process_error(
        "provider unavailable"
    )

    assert error["success"] is False
    assert error["error"] == "provider unavailable"

    assert processor.count() == 2

    status = processor.status()

    assert status["processed_responses"] == 2

    print("PASS | Response Processor")


if __name__ == "__main__":
    test_response_processor()

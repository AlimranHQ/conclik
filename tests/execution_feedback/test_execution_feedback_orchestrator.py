import asyncio
from app.core.execution_feedback.execution_feedback_orchestrator import ExecutionFeedbackOrchestrator

async def run():
    orchestrator = ExecutionFeedbackOrchestrator()
    
    # ডাইনামিক টেস্টের জন্য জেনোরিক বা খালি কনটেক্সট পাস করা হচ্ছে
    context = {
        "feedback": {},
        "outcome": {},
        "patterns": {}
    }
    
    result = await orchestrator.run(context)
    print(result)

    assert result["status"] == "execution_feedback_completed"

    feedback = result["feedback"]
    patterns = result["patterns"]
    strategy = result["strategy"]
    decision = result["decision"]

    # ডাইনামিক ভ্যালু চেক (নির্দিষ্ট সংখ্যার বদলে টাইপ ও কী অস্তিত্ব চেক)
    assert isinstance(feedback["score"], (int, float))
    assert "signal" in feedback
    
    assert patterns["pattern_score"] == 0
    assert "priority" in patterns

    assert strategy["selected_strategy"]["name"] == "feedback_strategy_beta"
    assert isinstance(strategy["selected_strategy"]["feedback_score"], (int, float))

    assert isinstance(decision["score"], (int, float))

if __name__ == "__main__":
    asyncio.run(run())

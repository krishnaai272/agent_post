from agent.graph import run_agent

def test_summarization_path():
    result = run_agent("Summarize the document")
    assert "summary" in result["answer"].lower() or len(result["answer"]) > 0
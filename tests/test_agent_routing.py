from agent.graph import run_agent

def test_agent_routes_to_qa():
    result = run_agent("What are the main types of machine learning?")
    assert isinstance(result["answer"], str)
    assert len(result["answer"]) > 0
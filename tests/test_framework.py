from shared.context import SharedContext
from agents.worker import AgentWorker

def test_agent_execution():
    context = SharedContext()
    agent = AgentWorker("agent_test", context)
    result = agent.execute("test_task")
    assert "executed task" in result

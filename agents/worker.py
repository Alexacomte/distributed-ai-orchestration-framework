import time
import random

class AgentWorker:
    def __init__(self, agent_id, context):
        self.agent_id = agent_id
        self.context = context

    def execute(self, task):
        time.sleep(random.uniform(0.1, 0.5))
        result = f"Agent {self.agent_id} executed task: {task}"
        print(result)
        self.context.set(self.agent_id, result)
        return result

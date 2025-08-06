from shared.context import SharedContext
from agents.worker import AgentWorker
from scheduler.scheduler import TaskScheduler

def launch():
    context = SharedContext()
    workers = [AgentWorker(f"agent_{i}", context) for i in range(3)]
    scheduler = TaskScheduler()

    for i in range(10):
        scheduler.add_task(f"task_{i}")

    scheduler.run(workers)

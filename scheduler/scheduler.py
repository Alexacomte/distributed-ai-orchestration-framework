import queue
import threading

class TaskScheduler:
    def __init__(self):
        self.task_queue = queue.Queue()
        self.running = False

    def add_task(self, task):
        self.task_queue.put(task)

    def run(self, workers):
        self.running = True
        while self.running:
            if not self.task_queue.empty():
                task = self.task_queue.get()
                worker = workers.pop(0)
                threading.Thread(target=worker.execute, args=(task,)).start()
                workers.append(worker)

    def stop(self):
        self.running = False

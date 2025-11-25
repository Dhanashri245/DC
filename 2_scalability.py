#2 Scalability in distributed environment//
import time, random
from queue import Queue
from threading import Thread

# Worker function: each thread will run this
def worker(q, wid):
    # Keep taking tasks from queue until we get None
    for task in iter(q.get, None):
        print(f"Worker {wid} processing: {task}")
        
        # Simulate work by waiting 1–3 seconds
        time.sleep(random.uniform(1, 3))
        
        print(f"Worker {wid} finished: {task}")
        
        # Tell queue that this task is completed
        q.task_done()

# Create a queue to store tasks
q = Queue()

# Create 2 worker threads
threads = [Thread(target=worker, args=(q, i), daemon=True) for i in range(2)]

# Start both worker threads
for t in threads:
    t.start()

# Add 5 tasks into the queue
for i in range(5):
    q.put(f"Task {i}")

# Wait until all tasks are fully processed
q.join()

# Send 'None' to each thread to tell them to stop
for _ in threads:
    q.put(None)
    
    
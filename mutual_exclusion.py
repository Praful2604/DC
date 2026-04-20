import threading
import time
import random

N = 3  # number of processes
processes = []
request_queue = []
lock = threading.Lock()


class Process(threading.Thread):
    def __init__(self, pid):
        super().__init__()
        self.pid = pid
        self.timestamp = 0

    def request_cs(self):
        global request_queue
        with lock:
            self.timestamp = time.time()
            request_queue.append((self.timestamp, self.pid))
            request_queue.sort()
            print(f"Process {self.pid} requesting CS with timestamp {self.timestamp} - mutual_exclusion.py:23")

    def enter_cs(self):
        print(f"Process {self.pid} ENTERING Critical Section - mutual_exclusion.py:26")
        time.sleep(random.randint(1, 3))
        print(f"Process {self.pid} EXITING Critical Section - mutual_exclusion.py:28")

    def release_cs(self):
        global request_queue
        with lock:
            request_queue = [req for req in request_queue if req[1] != self.pid]

    def run(self):
        time.sleep(random.randint(1, 5))
        self.request_cs()

        # Wait until this process is at the front of queue
        while True:
            with lock:
                if request_queue[0][1] == self.pid:
                    break
            time.sleep(1)

        self.enter_cs()
        self.release_cs()


# Create processes
for i in range(N):
    p = Process(i)
    processes.append(p)

# Start processes
for p in processes:
    p.start()

# Wait for completion
for p in processes:
    p.join()

print("All processes completed. - mutual_exclusion.py:63")
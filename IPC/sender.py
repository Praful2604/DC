import multiprocessing
import time

def producer(queue, name):
    messages = [
        f"{name}: Message 1",
        f"{name}: Message 2",
        f"{name}: Message 3",
        "EXIT"
    ]

    for msg in messages:
        print(f"{name} Producer: Sending {msg} - sender.py:13")
        queue.put(msg)
        time.sleep(1)

def main():
    queue1 = multiprocessing.Queue()
    queue2 = multiprocessing.Queue()

    sender1 = multiprocessing.Process(
        target=producer, args=(queue1, "Producer 1")
    )
    sender2 = multiprocessing.Process(
        target=producer, args=(queue2, "Producer 2")
    )

    sender1.start()
    sender2.start()

    sender1.join()
    sender2.join()

    print("All messages sent. Exiting. - sender.py:34")

if __name__ == "__main__":
    main()
import multiprocessing
import time

def producer(pipe, name):
    messages = [
        f"{name}: Message 1",
        f"{name}: Message 2",
        f"{name}: Message 3",
        "EXIT"
    ]

    for msg in messages:
        print(f"{name} Producer: Sending {msg} - receiver.py:13")
        pipe.send(msg)
        time.sleep(1)

    pipe.close()

def consumer(pipe, name):
    while True:
        msg = pipe.recv()
        print(f"{name} Consumer: Received {msg} - receiver.py:22")

        if msg == "EXIT":
            print(f"{name} Consumer: Terminating. - receiver.py:25")
            break

def main():
    parent_conn1, child_conn1 = multiprocessing.Pipe()
    parent_conn2, child_conn2 = multiprocessing.Pipe()

    sender1 = multiprocessing.Process(
        target=producer, args=(parent_conn1, "Producer 1")
    )
    sender2 = multiprocessing.Process(
        target=producer, args=(parent_conn2, "Producer 2")
    )

    receiver1 = multiprocessing.Process(
        target=consumer, args=(child_conn1, "Consumer 1")
    )
    receiver2 = multiprocessing.Process(
        target=consumer, args=(child_conn2, "Consumer 2")
    )

    sender1.start()
    sender2.start()
    receiver1.start()
    receiver2.start()

    sender1.join()
    sender2.join()
    receiver1.join()
    receiver2.join()

    print("All messages processed. Exiting. - receiver.py:56")

if __name__ == "__main__":
    main()
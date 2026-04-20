import random
import time

class Process:
    def __init__(self, process_id):
        self.process_id = process_id
        self.is_coordinator = False

    def __str__(self):
        return f"Process {self.process_id}"


class BullyElection:
    def __init__(self, num_processes):
        self.processes = [Process(i) for i in range(1, num_processes + 1)]
        self.coordinator = None

    def start_election(self, initiating_process):
        print(f"\nElection started by Process {initiating_process.process_id} - election.py:19")

        # Find all higher ID processes
        higher_processes = [
            p for p in self.processes
            if p.process_id > initiating_process.process_id
        ]

        if higher_processes:
            print(
                f"Process {initiating_process.process_id} sends ELECTION message "
                f"to {[p.process_id for p in higher_processes]}"
            )
            time.sleep(1)

            # Random higher process responds
            next_process = random.choice(higher_processes)
            print(f"Process {next_process.process_id} responds OK - election.py:36")

            return self.start_election(next_process)

        else:
            # No higher process → becomes coordinator
            self.coordinator = initiating_process
            self.coordinator.is_coordinator = True

            print(f"\nProcess {self.coordinator.process_id} becomes the COORDINATOR - election.py:45")
            self.send_coordinator_message(self.coordinator)

            return self.coordinator

    def send_coordinator_message(self, coordinator):
        print("\nCoordinator announcement: - election.py:51")
        for process in self.processes:
            if process != coordinator:
                print(
                    f"Process {coordinator.process_id} informs "
                    f"Process {process.process_id}"
                )


def main():
    num_processes = 10
    election_system = BullyElection(num_processes)

    print("Processes in the system: - election.py:64")
    for p in election_system.processes:
        print(f"Process {p.process_id} - election.py:66")

    initiating_process = random.choice(election_system.processes)
    election_system.start_election(initiating_process)


if __name__ == "__main__":
    main()
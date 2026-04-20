import networkx as nx

class DistributedFileSystem:
    def __init__(self):
        # Stores which process holds which file
        self.lock_table = {}

        # Wait-for graph (Directed Graph)
        self.wait_graph = nx.DiGraph()

    def request_file(self, process, file):
        """Process requests a file lock"""

        # If file is already locked
        if file in self.lock_table:
            holder = self.lock_table[file]
            print(f"{process} is waiting for {file} (held by {holder}) - deadlock.py:17")

            # Add edge in wait-for graph
            self.wait_graph.add_edge(process, holder)

            # Check for deadlock
            if self.detect_deadlock():
                print("\n⚠ Deadlock Detected! - deadlock.py:24")

                # Recover by releasing holder process
                print(f"Releasing resources of {holder} to break deadlock\n - deadlock.py:27")
                self.release_file(holder)

        else:
            print(f"{process} acquired {file} - deadlock.py:31")
            self.lock_table[file] = process
            self.wait_graph.add_node(process)

    def release_file(self, process):
        """Release all files held by a process"""

        files_to_release = [
            file for file, owner in self.lock_table.items()
            if owner == process
        ]

        for file in files_to_release:
            del self.lock_table[file]
            print(f"{process} released {file} - deadlock.py:45")

        # Remove process from wait graph
        if process in self.wait_graph:
            self.wait_graph.remove_node(process)

    def detect_deadlock(self):
        """Detect cycle in wait-for graph"""

        try:
            nx.find_cycle(self.wait_graph, orientation='original')
            return True
        except nx.NetworkXNoCycle:
            return False


# -------------------------------
# 🔹 Simulation of DFS
# -------------------------------
if __name__ == "__main__":
    dfs = DistributedFileSystem()

    # Simulated processes
    dfs.request_file("P1", "File_A")
    dfs.request_file("P2", "File_B")

    dfs.request_file("P1", "File_B")  # P1 waits
    dfs.request_file("P2", "File_A")  # Deadlock happens here



    #pip install networkx install this library
    
class LoadBalancer:
    def __init__(self, servers):
        self.servers = servers
        self.index = 0

    def get_server(self):
        # Select server using Round Robin
        server = self.servers[self.index]
        self.index = (self.index + 1) % len(self.servers)
        return server


# Simulated server processing function
def process_request(server, message):
    return f"{server} processed message: '{message}'"


# List of servers
servers = ["Server1", "Server2", "Server3", "Server4"]

# Create LoadBalancer object
load_balancer = LoadBalancer(servers)

# List of client requests/messages
messages = [
    "Hello",
    "Hi Praful",
    "Login Request",
    "Fetch Data",
    "Update Profile",
    "Logout",
    "Upload File",
    "Download File",
    "Search Query",
    "Payment Request"
]

# Simulation of load balancing
for i in range(len(messages)):
    server = load_balancer.get_server()
    message = messages[i]
    
    print(f"Request {i + 1}: '{message}' → Assigned to {server} - load_balancing.py:43")
    
    response = process_request(server, message)
    print(f"Response: {response}\n - load_balancing.py:46")
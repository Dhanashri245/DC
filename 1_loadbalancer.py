# Round Robin Load Balancer implementation

# Define the Load Balancer class
class RoundRobinLB:
    def __init__(self, servers):
        self.servers = servers         # List of servers to distribute requests to
        self.index = 0                 # Current index to track which server to use next

    # Method to get the next server for handling a request
    def next(self):
        server = self.servers[self.index]               # Select the server at current index
        self.index = (self.index + 1) % len(self.servers)  # Move to next server, wrap around using modulo
        return server                                   # Return the selected server

# Main program starts here
if __name__ == "__main__":
    servers = input("Enter server names (comma separated): ").split(',')  # Take server names from user input
    lb = RoundRobinLB(servers)                                           # Create a load balancer instance

    # Simulate 11 incoming requests
    for i in range(11):
        print(f"Request {i+1} handled by: {lb.next()}")  # Print which server handles each request

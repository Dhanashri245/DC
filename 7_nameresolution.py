# Class to simulate a simple Name Resolution Protocol (like DNS)
class NameResolver:
    def __init__(self):
        # Dictionary storing hostname -> IP address mappings
        self.records = {
            "example.com": "33.423.243.24",
            "openai.com": "12.233.32.44",
            "google.com": "54.234.678.98"
        }
        # Cache to store previously resolved hostnames for faster lookup
        self.cache = {}

    # Method to resolve hostname to IP address
    def resolve(self, hostname):
        # Check if hostname is already in cache
        if hostname in self.cache:
            return self.cache[hostname]  # Return cached IP if exists

        # Look up the hostname in the records dictionary
        ip_address = self.records.get(hostname)

        if ip_address:
            # Store in cache for future queries
            self.cache[hostname] = ip_address
            return ip_address  # Return the found IP address
        else:
            return None  # Hostname not found in records

# Main program execution
if __name__ == "__main__":
    resolver = NameResolver()  # Create a NameResolver object
    hostnames = ["example.com", "openai.com", "google.com", "not_exist.com"]  # List of hostnames to resolve

    # Loop through each hostname and resolve it
    for hostname in hostnames:
        ip = resolver.resolve(hostname)  # Resolve hostname to IP
        if ip:
            print(f"{hostname} ->resolves to--> {ip}")  # Print if IP found
        else:
            print(f"{hostname} does not exist")  # Print if hostname not found

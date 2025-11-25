from datetime import datetime, timedelta  # Import modules to handle time and time differences

def to_seconds(t):
    return datetime.strptime(t, "%M:%S")  # Convert string time (mm:ss) to datetime object

def berkeley(server, c1, c2):
    S  = to_seconds(server)  # Convert server time to datetime
    T1 = to_seconds(c1)      # Convert client1 time to datetime
    T2 = to_seconds(c2)      # Convert client2 time to datetime

    print(f"Server Clock  = {server}")  # Print original server time
    print(f"Client1 Clock = {c1}")      # Print original client1 time
    print(f"Client2 Clock = {c2}")      # Print original client2 time

    d1 = (T1 - S).total_seconds()  # Difference between client1 and server in seconds
    d2 = (T2 - S).total_seconds()  # Difference between client2 and server in seconds

    print(f"Diff1 = {d1} sec")  # Print client1 difference
    print(f"Diff2 = {d2} sec")  # Print client2 difference

    avg = (d1 + d2) / 2  # Calculate average difference
    print(f"Avg Diff = {avg} sec")  # Print average difference

    newS  = S  + timedelta(seconds=avg)       # Adjust server clock by average
    newC1 = T1 + timedelta(seconds=(avg - d1)) # Adjust client1 clock
    newC2 = T2 + timedelta(seconds=(avg - d2)) # Adjust client2 clock

    print("\n--- After Synchronization ---")
    print("Server   →", newS.strftime("%M:%S"))  # Print new server time
    print("Client1  →", newC1.strftime("%M:%S")) # Print new client1 time
    print("Client2  →", newC2.strftime("%M:%S")) # Print new client2 time

# MAIN
server  = input("Server Time (mm:ss): ")   # Input server time
client1 = input("Client1 Time (mm:ss): ") # Input client1 time
client2 = input("Client2 Time (mm:ss): ") # Input client2 time

berkeley(server, client1, client2)  # Call Berkeley function to synchronize clocks

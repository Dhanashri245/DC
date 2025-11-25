# server.py
import socket   # Import socket module for networking
import threading  # Import threading to handle multiple clients concurrently

def handle_client(client_socket, addr):
    """Function to handle communication with a single client"""
    print(f"Connected: {addr}")  # Print when a client connects
    while True:
        data = client_socket.recv(1024).decode('utf-8')  # Receive data from client
        if not data:  # If client disconnects, stop the loop
            break
        print(f"{addr} says: {data}")  # Print received message
        client_socket.send(f"Echo: {data}".encode('utf-8'))  # Echo message back to client
    client_socket.close()  # Close the client connection
    print(f"Disconnected: {addr}")  # Print when a client disconnects

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # Create TCP socket
    server.bind(('0.0.0.0', 12345))  # Bind socket to all interfaces on port 12345
    server.listen()  # Start listening for incoming connections
    print("Server started. Waiting for clients...")  # Show server is running

    while True:
        client_socket, addr = server.accept()  # Accept new client connection
        # Handle client in a new thread to allow multiple clients simultaneously
        threading.Thread(target=handle_client, args=(client_socket, addr), daemon=True).start()

if __name__ == "__main__":  # Ensures main() runs when script is executed
    main()

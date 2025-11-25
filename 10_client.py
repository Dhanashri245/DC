# client.py
import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("127.0.0.1", 12345))  # connect to server
client.send(b"Hello Server")
print(client.recv(1024).decode())
client.close()

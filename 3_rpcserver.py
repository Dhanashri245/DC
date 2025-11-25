from xmlrpc.server import SimpleXMLRPCServer   # Import the XML-RPC server class

# Define functions that clients can call
def add(x, y): return x + y                   # Function to add two numbers
def subtract(x, y): return x - y              # Function to subtract two numbers
def multiply(x, y): return x * y              # Function to multiply two numbers
def divide(x, y):                              # Function to divide two numbers safely
    return "Cannot divide by zero" if y == 0 else x / y

# Create the server on localhost (your PC) at port 8000
server = SimpleXMLRPCServer(("localhost", 8000))

server.register_introspection_functions()      # Allows clients to see available functions

# Register each function so they can be called remotely
for func in (add, subtract, multiply, divide):
    server.register_function(func)

print("Server running on port 8000...")        # Message to show the server is started

server.serve_forever()                         # Run the server forever, waiting for client requests

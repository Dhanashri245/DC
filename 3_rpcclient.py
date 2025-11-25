# Import the XML-RPC client library to communicate with the server
import xmlrpc.client

# Create a connection (proxy) to the RPC server running on localhost at port 8000
proxy = xmlrpc.client.ServerProxy("http://localhost:8000/")

print("Addition:", proxy.add(5, 3))

# Call the 'subtract' function on the server with values 10 and 3, and print the result
print("Subtraction:", proxy.subtract(10, 3))
print("Multiplication:", proxy.multiply(2, 2))
print("Division:", proxy.divide(2, 2))

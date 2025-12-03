import socket

# Create a client object for the Client side that uses IPv4 address and TCP protocol
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Create an error handling block
try:
    # Connect to the socket at the specified IP address and port number
    client_socket.connect(('127.0.0.1', 8888))
    # Print a message to show that the client is connected
    print("Connected to the server")

    # Send a message in bytes to the server. 
    client_socket.send("Hi, server! This is the client.".encode())
    # Confirm that the message is sent
    print("Message is sent to the server")

    # Set the maximum amount of data received from the server to 1024 bytes and convert the message into readable text
    response = client_socket.recv(1024).decode()
    # Print the message received from the server
    print("Message from the server: {resp}".format(resp = response)) 

except Exception as e:
    print("Something went wrong", e)

# Create a finally block to make sure connections are closed no matter what
finally:
    # Close the connection on the client's side
    client_socket.close()
    # Print a message stating the connection is closed
    print("Connection is closed")
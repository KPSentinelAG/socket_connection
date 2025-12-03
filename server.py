import socket

# Create a socket object for the Server side that uses IPv4 address and TCP protocol
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Create an error handling block
try:
    # Use the bind() function to give the server socket an IP address and a port number
    server_socket.bind(('127.0.0.1', 8888))

    # Put the server in listening mode to accept incoming connections 
    server_socket.listen()
    # Print a message to show that the server is running
    print("Server is listening on port: 8888")

    # When the server socket accepts a connection, it creates a client object with the IP address and port number of that client
    client_connection, address = server_socket.accept()
    # Print the client's IP address and port number
    print("The device {addr} made a connection".format(addr = address))

    # Set the maximum amount of data received from the client to 1024 bytes and convert the bytes into readable text
    data = client_connection.recv(1024).decode()
    # Print the data received from the client
    print("Received data: {dt}".format(dt = data))

    # Create a message to send back
    response = "Hello, is anyone home? This is the server."
    # Encode the message into bytes and use the send() function to send the message to the client
    client_connection.send(response.encode())
    # Print a message confirming that the response was sent
    print("Response sent to the client.")

except Exception as e:
    print("Something went wrong", e)

# Create a finally block to make sure connections are closed no matter what
finally:
    # Close the communication channel with the client and the server socket connection
    client_connection.close()
    server_socket.close()
    # Print a message stating the connections are closed
    print("Connections are closed")
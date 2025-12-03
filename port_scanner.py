import socket

# Define the localhost as the target IP address 
target = "127.0.0.1"
# Use to store a list of open ports
open_ports = []
# Use to store a list of closed ports
closed_ports = []

# Create a while loop to get port range from the user
while(True):
    #Prompt the user to enter the lower and higher port number
    lower_port = int(input("Enter the lower port: "))
    higher_port = int(input("Enter the higher port: "))

    # Check that the port range is between 1 and 65535 and that the lower port number is less than or equal to the higher port number
    if 1 <= lower_port <= 65535 and 1 <= higher_port <= 65535 and lower_port <= higher_port:

        #Create an error handling block
        try:
            # Iterate through the port range
            for port in range(lower_port, higher_port + 1):
                # Print the port number being scanned
                print("Scanning port:", port)

                # Create a socket object for the port scanning that uses IPv4 address and TCP protocol
                socket_connection = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                # Set a timeout value so the scanner does not wait too long
                socket_connection.settimeout(0.5)

                # Use the connect_ex() function to connect to the target IP address and port number
                result = socket_connection.connect_ex((target, port))

                # If the port is open, add it to the open list
                if result == 0:
                    open_ports.append(port)
                # If the port is closed, add it to the closed ports list
                else: 
                    closed_ports.append(port)

                # Close the socket connection
                socket_connection.close()

        except Exception as e:
            print("Something went wrong", e)

        # Get out of the loop when scanning is complete
        break
    
    # If the port range is invalid, tell the user to enter the range again
    else:
        print("This range is invalid. Please try again")

# Print the list of open ports
print ("Open ports are: ", open_ports)
# Print the list of closed ports
print ("Closed ports are: ", closed_ports)
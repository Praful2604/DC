import socket

# Create socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server
client_socket.connect(("127.0.0.1", 5000))
print("Connected to chat server.  Untitled1:11  client_server.py:11 - client.py:8")

while True:
    client_msg = input("Client: ")

    # Send message
    client_socket.sendall(client_msg.encode())

    if client_msg.lower() == "bye":
        break

    # Receive response
    server_msg = client_socket.recv(1024).decode()
    print("Server:  Untitled1:24  client_server.py:24 - client.py:21", server_msg)

    if server_msg.lower() == "bye":
        break

# Close connection
client_socket.close()
print("Chat closed.  Untitled1:31  client_server.py:31 - client.py:28")


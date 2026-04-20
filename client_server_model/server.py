import socket

# Create socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind socket
server_socket.bind(("127.0.0.1", 5000))

# Listen for connections
server_socket.listen(1)

print("Chat Server started...  Untitled1:48  client_ - server.py:12")
print("Waiting for client...  Untitled1:49  client_ - server.py:13")

# Accept client connection
conn, addr = server_socket.accept()
print("Client connected from:  Untitled1:53  client_ - server.py:17", addr)

while True:
    # Receive message from client
    client_msg = conn.recv(1024).decode()

    if client_msg.lower() == "bye":
        print("Client ended the chat.  Untitled1:60  client_ - server.py:24")
        break

    print("Client:  Untitled1:63  client_ - server.py:27", client_msg)

    # Send reply
    server_msg = input("Server: ")
    conn.sendall(server_msg.encode())

    if server_msg.lower() == "bye":
        break

# Close connections
conn.close()
server_socket.close()
print("Chat closed.  Untitled1:75  client_ - server.py:39")
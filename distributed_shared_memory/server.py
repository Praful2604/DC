import socket
import threading

# Shared memory
shared_memory = {}

# Lock for synchronization
memory_lock = threading.Lock()


def handle_client(client_socket, client_address):
    print(f"[CONNECTED] {client_address} - server.py:12")

    try:
        while True:
            request = client_socket.recv(1024).decode().strip()

            if not request:
                break

            parts = request.split()

            if len(parts) == 0:
                client_socket.send("Invalid request".encode())
                continue

            command = parts[0].upper()

            # READ operation
            if command == "READ":
                if len(parts) != 2:
                    response = "Usage: READ <key>"
                else:
                    key = parts[1]
                    with memory_lock:
                        value = shared_memory.get(key, None)

                    if value is None:
                        response = f"{key} : Not Found"
                    else:
                        response = f"{key} : {value}"

            # WRITE operation
            elif command == "WRITE":
                if len(parts) != 3:
                    response = "Usage: WRITE <key> <value>"
                else:
                    key, value = parts[1], parts[2]
                    with memory_lock:
                        shared_memory[key] = value
                    response = f"{key} stored with value {value}"

            else:
                response = "Invalid Command"

            client_socket.send(response.encode())

    except Exception as e:
        print(f"[ERROR] {client_address}: {e} - server.py:59")

    finally:
        print(f"[DISCONNECTED] {client_address} - server.py:62")
        client_socket.close()


def start_server(host='127.0.0.1', port=12345):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((host, port))
    server.listen(5)

    print(f"[STARTED] Server running on {host}:{port} - server.py:71")

    while True:
        client_socket, client_address = server.accept()

        thread = threading.Thread(
            target=handle_client,
            args=(client_socket, client_address),
            daemon=True
        )
        thread.start()


if __name__ == "__main__":
    start_server()




    # cmd will be
    #WRITE x 100
    #READ x
    #READ y
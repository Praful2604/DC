import socket


def connect_to_server(host='127.0.0.1', port=12345):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((host, port))
    return client


def run_client():
    client_socket = connect_to_server()

    print("Connected to DSM Server - client.py:13")
    print("Commands: - client.py:14")
    print("WRITE key value - client.py:15")
    print("READ key - client.py:16")
    print("Type 'exit' to quit\n - client.py:17")

    try:
        while True:
            request = input("Enter command: ")

            if request.lower() == "exit":
                break

            client_socket.send(request.encode())

            response = client_socket.recv(1024).decode()
            print("Server: - client.py:29", response)

    except Exception as e:
        print("Error: - client.py:32", e)

    finally:
        client_socket.close()
        print("Disconnected - client.py:36")


if __name__ == "__main__":
    run_client()


      # cmd will be
    #WRITE x 100
    #READ x
    #READ y
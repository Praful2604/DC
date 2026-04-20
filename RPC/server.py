import socket

def server_program():
    host = "127.0.0.1"
    port = 5000

    server_socket = socket.socket()
    server_socket.bind((host, port))
    server_socket.listen(1)

    print(f"Server listening on {host}:{port}... - server.py:11")

    conn, address = server_socket.accept()
    print(f"Connection from: {address} - server.py:14")

    while True:
        data = conn.recv(1024).decode()

        if not data:
            break

        try:
            num1, operator, num2 = data.split()
            num1 = float(num1)
            num2 = float(num2)

            if operator == '+':
                result = num1 + num2
            elif operator == '-':
                result = num1 - num2
            elif operator == '*':
                result = num1 * num2
            elif operator == '/':
                if num2 == 0:
                    result = "Division by zero error!"
                else:
                    result = num1 / num2
            else:
                result = "Invalid operator"

            conn.send(str(result).encode())

        except ValueError:
            conn.send("Invalid input. Please enter numbers and a valid operator.".encode())

        except Exception as e:
            conn.send(f"An error occurred: {e}".encode())

    conn.close()
    print("Connection closed. - server.py:50")

    server_socket.close()
    print("Server stopped. - server.py:53")

if __name__ == "__main__":
    server_program()
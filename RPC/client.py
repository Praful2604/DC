import socket

def client_program():
    host = input("Enter server IP address: ")
    port = 5000

    client_socket = socket.socket()

    try:
        client_socket.connect((host, port))
        print(f"Connected to server at {host}. - client.py:11")
    except ConnectionRefusedError:
        print("Server is not running or could not be reached. - client.py:13")
        return

    while True:
        print("\nAvailable operations: - client.py:17")
        print("1. Addition (+) - client.py:18")
        print("2. Subtraction () - client.py:19")
        print("3. Multiplication (*) - client.py:20")
        print("4. Division (/) - client.py:21")
        print("5. Exit - client.py:22")

        choice = input("Enter your choice (1-5): ")

        if choice == '5':
            break

        if choice in ('1', '2', '3', '4'):
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

                if choice == '1':
                    operator = '+'
                elif choice == '2':
                    operator = '-'
                elif choice == '3':
                    operator = '*'
                elif choice == '4':
                    operator = '/'

                expression = f"{num1} {operator} {num2}"

                client_socket.send(expression.encode())
                data = client_socket.recv(1024).decode()

                print("Result from server: - client.py:48", data)

            except ValueError:
                print("Invalid input. Please enter valid numbers. - client.py:51")
        else:
            print("Invalid choice. Please enter a number between 1 and 5. - client.py:53")

    client_socket.close()
    print("Connection closed. - client.py:56")

if __name__ == "__main__":
    client_program()
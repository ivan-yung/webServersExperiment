import socket

# Server configuration
HOST = '127.0.0.1'
PORT = 7000

# Create TCP socket
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
    server_socket.bind((HOST, PORT))
    server_socket.listen()
    print(f"Server listening on {HOST}:{PORT}")

    while True:
        # Accept connection
        client_socket, (client_addr, client_port) = server_socket.accept()
        print(f"Connection from {client_addr}:{client_port}")

        while True:
            # Receive data
            data = client_socket.recv(1024)

            # Handle ping request
            if data == b"ping":
                print(f"Received ping from {client_addr}:{client_port}")
                client_socket.sendall(b"pong")

            # Client disconnected
            elif not data:
                client_socket.close()
                print(f"Connection closed from {client_addr}:{client_port}")
                break
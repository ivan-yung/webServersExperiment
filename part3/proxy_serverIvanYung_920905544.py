import socket
import json

# Proxy configuration
PROXY_HOST = '127.0.0.1'
PROXY_PORT = 5500

# IP Blocklist
BLOCKLIST = ['10.0.0.5', '192.168.1.100']

# Create TCP socket
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as proxy_socket:
    proxy_socket.bind((PROXY_HOST, PROXY_PORT))
    proxy_socket.listen()
    print(f"Proxy listening on {PROXY_HOST}:{PROXY_PORT}")

    while True:
        client_socket, (client_addr, client_port) = proxy_socket.accept()
        print(f"Client connected: {client_addr}:{client_port}")

        while True:
            data = client_socket.recv(1024)
            if not data:
                client_socket.close()
                print(f"Client disconnected: {client_addr}:{client_port}")
                break
            try:
                request = json.loads(data.decode())
                server_ip = request['server_ip']
                server_port = request['server_port']
                message = request['message']

                print(f"Request: {server_ip}:{server_port} - {message}")

                # Check if server IP is blocked
                if server_ip in BLOCKLIST:
                    print(f"Blocked IP: {server_ip}")
                    client_socket.sendall(b"Error")
                    continue

                # Forward request to server
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
                    server_socket.connect((server_ip, server_port))
                    server_socket.sendall(message.encode())
                    response = server_socket.recv(1024)

                    client_socket.sendall(response)
                    print(f"Response: {response.decode()}")

            except Exception as e:
                print(f"Error: {e}")
                client_socket.sendall(b"Error")
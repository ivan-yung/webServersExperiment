import socket
import json
from time import sleep

# Proxy configuration
PROXY_HOST = '127.0.0.1'
PROXY_PORT = 5500

# Create TCP socket
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    # Connect to proxy server
    s.connect((PROXY_HOST, PROXY_PORT))
    print(f"Connected to proxy at {PROXY_HOST}:{PROXY_PORT}")

    while True:
        # Create JSON request
        request = {
            "server_ip": "127.0.0.1",
            "server_port": 7000,
            "message": "ping"
        }

        # Send request to proxy
        s.sendall(json.dumps(request).encode())

        # Receive response from proxy
        response = s.recv(1024)

        # Print response
        print(f"Received: {response.decode()!r}")
        sleep(1)
import socket
import math

# specify server host and port to connect to
SERVER_HOST = '127.0.0.1'
SERVER_PORT = 5500

file = "A" * 100 * 1024 * 1024
CHUNK = 8129

# open a new datagram socket
with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client_socket:
    file_encoded = file.encode()
    data_size = len(file_encoded)
    
    total = math.ceil(data_size / CHUNK)
    for i in range(total):
        
        start = i * CHUNK
        end = (i + 1) * CHUNK
        # Get the chunk of data
        chunk = file_encoded[start:end]

        client_socket.sendto(chunk, (SERVER_HOST, SERVER_PORT))


        client_socket.sendto(b"END", (SERVER_HOST, SERVER_PORT))
        
    print("All chunks sent.")

import socket
from datetime import datetime
import time
# specify host and port to receive messages on
HOST = '127.0.0.1'
PORT = 5500

# thruput = bytes/time

BUFFER = 10240

# create a new datagram socket
with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server_socket:
    # bind this socket to OS
    server_socket.bind((HOST, PORT))
    
    total_data_received = 0
    start_time = None

    # receive messages indefinitely
    while True:
        
        data, addr = server_socket.recvfrom(BUFFER)

        if start_time is None:
            start_time = time.time()
        
        if data == b"END":
            print("\nReceived END signal from client.")
            break
        
        total_data_received += len(data)
        
        
    end_time = time.time()
        
    # Calculate duration and throughput
    if start_time:
        duration = end_time - start_time
        if duration > 0:
            # Calculate throughput in KB per second
            throughput = (total_data_received / (1024)) / duration
            print(f"Time taken to receive: {duration:.2f} seconds")
            print(f"Server-side throughput: {throughput:.2f} KB/s")
        else:
            print("Data received too quickly to measure throughput.")
    else:
        print("No data was received.")
        
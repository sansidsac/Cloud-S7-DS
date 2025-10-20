import socket
from datetime import datetime

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.bind(('127.0.0.1', 65432))
    print("UDP Server listening on 127.0.0.1:65432")
    while True:
        data, addr = s.recvfrom(1024)
        command = data.decode()
        print(f"Received from {addr}: {command}")
        
        if command == 'HELLO':
            response = "Hello client"
        elif command == 'DATE':
            response = datetime.now().strftime("%Y-%m-%d")
        elif command == 'TIME':
            response = datetime.now().strftime("%H:%M:%S")
        elif command == 'CLOSE':
            response = "Goodbye"
            s.sendto(response.encode(), addr)
            print("Connection closed.")
            break
        else:
            response = "Unknown command"
        
        s.sendto(response.encode(), addr)

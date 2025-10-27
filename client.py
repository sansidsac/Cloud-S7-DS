import socket
from datetime import datetime

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect(('127.0.0.1', 65432))
    while True:
        message = input("Enter message to send (or 'EXIT' to quit): ")
        send_time = datetime.now().strftime('%H:%M:%S')
        s.sendall(message.encode())
        if message == 'EXIT':
            break
        data = s.recv(1024)
        receive_time = datetime.now().strftime('%H:%M:%S')
        print(f"Received from server: {data.decode()}")
        round_trip_time = datetime.strptime(receive_time, '%H:%M:%S') - datetime.strptime(send_time, '%H:%M:%S')
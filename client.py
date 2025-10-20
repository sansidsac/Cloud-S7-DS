import socket

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect(('127.0.0.1', 65432))
    while True:
        message = input("Enter message to send (or 'EXIT' to quit): ")
        s.sendall(message.encode())
        if message == 'EXIT':
            break
        data = s.recv(1024)
        print(f"Received from server: {data.decode()}")
import socket

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    while True:
        message = input("Enter message to send (or 'EXIT' to quit): ")
        s.sendto(message.encode(), ('127.0.0.1', 65432))
        if message == 'EXIT':
            break
        data, _ = s.recvfrom(1024)
        print(f"Received from server: {data.decode()}")

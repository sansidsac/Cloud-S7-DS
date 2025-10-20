import socket

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    while True:
        message = input("Enter command (HELLO/DATE/TIME/CLOSE): ")
        s.sendto(message.encode(), ('127.0.0.1', 65432))
        if message == 'CLOSE':
            data, addr = s.recvfrom(1024)
            print(f"Server: {data.decode()}")
            break
        data, addr = s.recvfrom(1024)
        print(f"Server: {data.decode()}")

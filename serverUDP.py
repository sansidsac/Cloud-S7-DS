import socket

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.bind(('127.0.0.1', 65432))
    print("UDP Server listening on 127.0.0.1:65432")
    while True:
        data, addr = s.recvfrom(1024)
        if not data or data == b'EXIT':
            break
        print(f"Received from {addr}: {data.decode()}")
        response = input("Server response: ")
        s.sendto(response.encode(), addr)
    print("Connection closed.")

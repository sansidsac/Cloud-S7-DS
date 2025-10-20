import socket
HOST='127.0.0.1'
PORT=65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print(f"Socket listening on {HOST}:{PORT}")
    conn, addr=s.accept()
    with conn:
        print(f"Client connected with address {addr}")
        while True:
            data=conn.recv(1024)
            print(f"Client send message : {data.decode()}")
            if data.decode()=="EXIT":
                break
            conn.sendall(data)
        conn.close()


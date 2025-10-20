import socket
import threading

HOST = '127.0.0.1'
PORT = 12345

clients={}

def broadcast(message, sender_socket):
    for conn in clients:
        if conn != sender_socket:
            conn.sendall(message.encode())

def handle_client(conn):
    username = conn.recv(1024).decode()
    clients[conn] = username
    broadcast(f"{username} has joined the chat.", conn)
    print(f"{username} connected.")
    while True:
        message = conn.recv(1024).decode()
        if message == "EXIT":
            break
        broadcast(f"{username}: {message}", conn)
    print(f"{username} disconnected.")
    broadcast(f"{username} has left the chat.", conn)
    del clients[conn]
    conn.close()

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print(f"Chat server listening on {HOST}:{PORT}")
    while True:
        conn, addr = s.accept()
        threading.Thread(target=handle_client, args=(conn,)).start()
        
        
        
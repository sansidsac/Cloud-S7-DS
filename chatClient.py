import socket
import threading
import tkinter as tk
from tkinter import scrolledtext, messagebox, simpledialog

HOST = '127.0.0.1'
PORT = 12345

def receive_messages(s, chat_area):
    while True:
        message=s.recv(1024).decode()
        chat_area.configure(state=tk.NORMAL)
        chat_area.insert(tk.END, message + "\n")
        chat_area.configure(state=tk.DISABLED)

def send_message(s, entry, chat_area):
    message = entry.get()
    s.sendall(message.encode())
    entry.delete(0, tk.END)
    chat_area.configure(state=tk.NORMAL)
    chat_area.insert(tk.END, f"You: {message}\n")
    chat_area.configure(state=tk.DISABLED)
    if message == "EXIT":
        s.close()
        root.quit()
        messagebox.showinfo("Disconnected", "You have left the chat.")

root = tk.Tk()
root.title("Chat Client")

chat_area = scrolledtext.ScrolledText(root, state=tk.DISABLED)
chat_area.pack(padx=10, pady=10)

entry = tk.Entry(root)
entry.pack(padx=10, pady=10)

send_button = tk.Button(root, text="Send", command=lambda: send_message(s, entry, chat_area))
send_button.pack(padx=10, pady=10)
username = simpledialog.askstring("Username", "Enter your username:", parent=root)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    s.sendall(username.encode())
    threading.Thread(target=receive_messages, args=(s, chat_area), daemon=True).start()
    root.mainloop()
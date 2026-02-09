import socket
import datetime

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(('localhost', 5000))
server_socket.listen(1)

print("Server started. Waiting for client connection...")
conn, addr = server_socket.accept()
print(f"Connected with {addr}")

while True:
    msg = conn.recv(1024).decode()
    time_stamp = datetime.datetime.now().strftime("%H:%M:%S")
    print(f"[{time_stamp}] Client: {msg}")

    if msg.lower() == "quit":
        print("Client ended the chat.")
        conn.close()
        break

    reply = input("You: ")
    conn.send(reply.encode())

    if reply.lower() == "quit":
        print("You ended the chat.")
        conn.close()
        break

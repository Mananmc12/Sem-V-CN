import socket
import datetime

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(('localhost', 5000))
print("Client: Connected to the Server.\n")

while True:
    msg = input("You: ")
    client_socket.send(msg.encode())

    if msg.lower() == "quit":
        print("You ended the chat.")
        client_socket.close()
        break

    reply = client_socket.recv(1024).decode()
    time_stamp = datetime.datetime.now().strftime("%H:%M:%S")
    print(f"[{time_stamp}] Server: {reply}")

    if reply.lower() == "quit":
        print("Server ended the chat.")
        client_socket.close()
        break

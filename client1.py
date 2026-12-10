import socket
import threading

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server = ("127.0.0.1", 5000)

client.sendto(b"REGISTER|Client 1", server)

def receive():
    while True:
        try:
            data, addr = client.recvfrom(1024)
            print("\n" + data.decode())
            print("Enter: ", end="", flush=True)
        except:
            break

threading.Thread(target=receive, daemon=True).start()

while True:
    message = input("Enter: ")

    if message.lower() == "exit":
        break

    data = "MSG|Client 1|" + message
    client.sendto(data.encode(), server)

client.close()
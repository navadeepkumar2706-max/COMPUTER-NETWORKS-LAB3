import socket

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind(("127.0.0.1", 5000))

clients = {}

print("UDP Server Started")

while True:
    data, address = server.recvfrom(1024)
    message = data.decode()

    if message.startswith("REGISTER|"):
        name = message.split("|")[1]
        clients[name] = address
        print(name, "connected")

    elif message.startswith("MSG|"):
        parts = message.split("|", 2)
        sender = parts[1]
        text = parts[2]

        print(sender, ":", text)

        for name, addr in clients.items():
            if name != sender:
                reply = f"{sender}: {text}"
                server.sendto(reply.encode(), addr)
                print("Forwarded to", name)
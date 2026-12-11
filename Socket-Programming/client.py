import socket

client=socket.socket()

client.connect(("127.0.0.1",1337))

while True:

    message=input("Enter what you want to send : ")

    if message.lower() == "exit":
        client.sendall("User left".encode())
        break

    client.sendall(message.encode())

    response=client.recv(1024)

    print("Server says:",response.decode())

client.close()
import socket
from cryptography.fernet import Fernet

key = b"Q7mX2pL9vR4kT8nW3cY6aB1dF5hJ0sGzE2uI9oPqVxA="

fnt = Fernet(key)

client=socket.socket()

client.connect(("127.0.0.1",1337))

while True:

    message=input("Enter what you want to send : ")

    if message.lower() == "exit":
        client.sendall("User left".encode())
        break

    client_final= fnt.encrypt(message.encode())

    client.sendall(client_final)

    response=client.recv(1024)

    response_final = fnt.decrypt(response.decode())

    print("Server says:",response_final.decode())

client.close()

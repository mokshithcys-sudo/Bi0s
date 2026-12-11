import socket
from cryptography.fernet import Fernet

key = b"Q7mX2pL9vR4kT8nW3cY6aB1dF5hJ0sGzE2uI9oPqVxA="

fnt = Fernet(key)

server =socket.socket()

server.bind(("localhost",1337))

server.listen(2)    

client,address=server.accept()

print("Address :",address)
while True:
    data_final = client.recv(1024)

    data_final = fnt.decrypt(data_final)

    print("Client says:", data_final.decode())

    server_message=input("Enter what you want to send from server : ")
    
    if server_message.lower()== "exit":
        client.sendall("User left".encode())
        break

    server_message_final = fnt.encrypt(server_message.encode())
    
    client.sendall(server_message_final)

client.close()

server.close()

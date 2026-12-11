import socket 

server =socket.socket()

server.bind(("localhost",1337))

server.listen(2)    

client,address=server.accept()

print("Address :",address)
while True:
    data=client.recv(1024)

    print("Client says:", data.decode())

    server_message=input("Enter what you want to send from server : ")
    
    if server_message.lower()== "exit":
        client.sendall("User left".encode())
        break

    client.sendall(server_message.encode())

client.close()

server.close()

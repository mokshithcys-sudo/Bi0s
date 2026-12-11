# Socket Programming

- **Socket Programming** is a method of communication between two or more devices over a network using sockets.

- A socket is an endpoint that allows two programs to send and receive data over a network.

<img width="1200" height="800" alt="resized_writeup_1200x800" src="https://github.com/user-attachments/assets/4caa3c9a-1a75-43d9-8466-fd48e9f0d394" />

## Types of Sockets

### TCP (Transmission Control Protocol)
- Connection-oriented
- Reliable data transmission
- Maintains data order
- Uses a three-way handshake

### UPD (User Datagram Protocol)
- Connectionless
- Faster with lower Dependency
- Does not guarantee delivery or ordering

## Important Socket Functions

| Function | Purpose |
|:---|:---|
| `socket()` | Creates a socket |
| `bind()` | Assigns IP and port |
| `listen()` | Waits for connections |
| `accept()` | Accepts client connection |
| `connect()` | Connects to server |
| `sendall()` | Sends all supplied data |
| `recv()` | Receives data |
| `close()` | Closes socket |

### socket()

This function is mainly used for starting a connection or can be said as\
creating a socket object which allows to start a communication between \
two or more devices. Basic syntax:
```
import socket

s = socket.socket()
```
By default we are given IPv4 and TCP option if not we can even give by\
your requirement that is IPv4, IPv6 and TCP or UDP
1. socket.AF_INET – Specifies IPv4 addressing.
2. socket.AF_INET6 - Specifies IPv6 addressing.
3. socket.SOCK_STREAM – Specifies TCP communication.
4. socket.SOCK_DGRAM - Specifies UDP communication.

Based on our requirement we can have 4 combinations:

- IPv4 + TCP	socket.socket(socket.AF_INET, socket.SOCK_STREAM)
- IPv4 + UDP	socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
- IPv6 + TCP	socket.socket(socket.AF_INET6, socket.SOCK_STREAM)
- IPv6 + UDP	socket.socket(socket.AF_INET6, socket.SOCK_DGRAM)

### bind()
This command is used to assign an IP address and port number to a\
socket, in simple terms bind() will tell to use this ip and port number\
for communication. Basic syntax:
```
server.bind((host,port))
```
Here we are using double (()) because we are assign the values as a tuple\
we can also use the syntax:
```
details=(host,port)

server.bind(details)
```

### listen()
This command is used to start listening for incoming client connection requests.\
Think of it like opening a reception desk: the server is ready to receive clients,\ 
but it hasn't accepted anyone yet. 
```
server.listen(backlog)
```
here backlog means the maximum number of pending requests that can wait in the \
queue before accepting the first person. 

if for example the value of backlog is 5, that means there can be at most 5 devices\
in the queue before accepting the current user.


### accept()
This command is used to accept an incoming client connection. It is one of the \
most important commands when creating a TCP client-server applications\
The basic syntax for it is:
```
client_socket, client_address = server_socket.accept()
```
Here client_socket stores the socket number and client_address stores the\
IPv4 or IPv6 address based on the requirement.

And it is not used in UDP based connection as it does not require a connection\
to be established before sending data, in general UDP uses the command **recvfrom(1024)**\
and also it does not use **send()** instead it uses **sendto()**

### connect()
This command is used by a client to establish a connection with a server.\
It tell python which server you want to connect and you need to give the\
IP address and the port number you want to connect.
```
client_socket.connect((IP_ADDRESS, PORT))
```

### sendall()
This command is used to send data to the listeners through an established \
socket connection, The basic syntax is
```
socket.sendall(data)
```
here data means the data you want to send. Usually this command is associated\
with .encode() as the communication can only be happened when only the data \
is shared in the form of bytes so the .encode() function changes the data into\
to bytes and transport and .decode is used to transform from bytes to strings\

### recv()
This command is used to receive data sent from another device or application \
through a network connection. The basic syntax is 
```
data = client_socket.recv(1024)
```
Here 1024 does not mean Python will always receive exactly 1024 bytes. It means \
it can receive up to 1024 bytes in that call. And after this command we use the\
command .decode() to convert bytes to string 

### close()
This command is used to close a socket connection when communication is finished.\
Example when we call on a mobile after finishing the talking, they hang up. \
Similarly close() command tells the operating system to stop/close the connection\
```
socket.close()
```

## Basic Server Workflow

1. Create Socket
2. Bind IP address and Port
3. Listen for connection
4. Receive client data
5. Send responce
6. Close connection

## Basic Client Workflow

1. Create Socket
2. Connect to server
3. Send data
4. Receive response
5. Close connection


### Basic Server side code
```
import socket

# Create socket
server = socket.socket()

# Bind IP address and port
server.bind(("127.0.0.1", 12345))

# Listen for connections
server.listen(1)

print("Server is waiting for connection...")

# Accept client connection
conn, addr = server.accept()

print("Connected to:", addr)

# Receive message
data = conn.recv(1024).decode()

print("Client says: ", data)

# Send response
conn.send("Hello Client! ".encode())

# Close connection
conn.close()
server.close()
```

### Basic Client side code
```
import socket

# Create socket
client = socket.socket(s)

# Connect to server
client.connect(("127.0.0.1", 12345))

# Send message
client.send("Hello Server!".encode())

# Receive response
data = client.recv(1024).decode()

print("Server says :", data)

# Close connection
client.close()
```

## Some applications

- Chat applications
- File transfer applications
- Web servers
- Network monitoring
- Network diagnostic tools
- Client-server applications



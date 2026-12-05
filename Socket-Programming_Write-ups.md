# Socket Programming

**Socket Programming** is a method of communication between two \
or more devices over a network using sockets.

A socket is an endpoint that allows two programs to send and\
receive data over a network.

<img width="1536" height="1024" alt="image" src="https://github.com/user-attachments/assets/27ff0848-0f08-4c4d-9a20-40a4568b4bc6" />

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

## 3. Important Socket Functions

| Function | Purpose |
|:---|:---|
| `socket()` | Creates a socket |
| `bind()` | Assigns IP and port |
| `listen()` | Waits for connections |
| `accept()` | Accepts client connection |
| `connect()` | Connects to server |
| `send()` | Sends data |
| `sendall()` | Sends all supplied data |
| `recv()` | Receives data |
| `close()` | Closes socket |



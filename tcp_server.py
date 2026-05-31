import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("localhost", 9999))

server.listen(1)

print("Server Waiting...")

conn, addr = server.accept()

print("Connected by:", addr)

message = conn.recv(1024).decode()

if message == "SYN":
    print("Received SYN")
    
    conn.send("SYN-ACK".encode())

message = conn.recv(1024).decode()

if message == "ACK":
    print("Connection Established")

conn.close()
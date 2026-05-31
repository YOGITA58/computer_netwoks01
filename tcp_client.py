import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("localhost", 9999))

client.send("SYN".encode())

reply = client.recv(1024).decode()

print("Server:", reply)

if reply == "SYN-ACK":
    client.send("ACK".encode())

print("TCP Handshake Completed")

client.close()
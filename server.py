
import socket

HOST = "127.0.0.1"
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind((HOST, PORT))
server.listen()

print("Server menunggu client...")

conn, addr = server.accept()

with conn:
    print("Client terhubung:", addr)

    pesan = conn.recv(1024).decode()

    print("Pesan dari client:", pesan)

    conn.sendall(pesan.encode())

    print("Pesan berhasil dikirim kembali!")

server.close()

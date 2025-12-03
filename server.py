import socket

# Buat socket TCP/IP
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Tentukan alamat IP dan port
server_address = ('localhost', 65432)
server_socket.bind(server_address)

# Mulai mendengarkan koneksi
server_socket.listen(1)
print("Server siap, menunggu koneksi...")

# Terima koneksi dari client
connection, client_address = server_socket.accept()
print(f"Koneksi dari: {client_address}")

# Terima pesan dari client
data = connection.recv(1024)
print("Pesan dari client:", data.decode())

# Tutup koneksi
connection.close()
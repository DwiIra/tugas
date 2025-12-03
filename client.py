import socket

# Buat socket TCP/IP
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Hubungkan ke server
server_address = ('localhost', 65432)
client_socket.connect(server_address)

# Kirim pesan ke server
message = "Hello Server"
client_socket.sendall(message.encode())
print("Pesan terkirim:", message)

# Tutup koneksi
client_socket.close()
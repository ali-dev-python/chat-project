import socket

host = '127.0.0.1'
port = 1234
address = (host,port)

client_soket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

client_soket.connect((host,port))
print(f'client connected to {host}:{port}')

client_soket.sendall('Hello server !!!'.encode('utf-8'))

while True:
    try:
     data = client_soket.recv(1024)
     if not data:
        break
    except ConnectionResetError:
        break

client_soket.close()
print('connection is closed')


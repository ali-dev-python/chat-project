import socket

host = '127.0.0.1'
port = 1234
address = (host,port)

server_soket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

server_soket.bind((address))

server_soket.listen(5)
print(f'server is listening on {host}:{port}')

while True:
    clinet_soket , clinet_address = server_soket.accept()
    print(f'accepted a new connection from{clinet_address}')

    while True:
      try:

        data = clinet_soket.recv(1024)
        if not data:
            break

        clinet_soket.sendall(data)
      except ConnectionResetError:
         break
    clinet_soket.close()
    print(f'connection whith {clinet_address}closed')
    
    if data:
       print(data)
    
    server_soket.close()
    print('server is shut down')


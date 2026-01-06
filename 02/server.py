from socket_customing import Client
import socket
import select

def get_username(client):
    handle_sender(client)
    username = client.recv_buff.get().decode()
    print(f'{client} is called {username!r}')
    client.username = username

def notify_clients(user, clients, status):
    for client in clients:
        data = user.username.encode() + b" " + b"s" + b" " + f'{status}'.encode()
        client.send_buff.put(data)

def handle_new_connection(server, clients):
    client, _ = server.accept()
    print(f'{_} connected')
    client.setblocking(False)
    get_username(client)
    notify_clients(client, clients, 1)
    clients.append(client)

def broadcast_message(sender, receivers):
    data = sender.recv_buff.get()
    for receiver in receivers:
        receiver.send_buff.put(data)

def handle_receiver(receiver):
    while not receiver.send_buff.empty():
        try:
            data = receiver.send_buff.get()
            data_header = f"{len(data):<2048}".encode()
            receiver.sendall(data_header + data)
            print(f'{data} sent to {receiver}')
        except Exception as e:
            print('sending failed')
            print(e)

def handle_sender(sender):
    total_data = b''
    try:
        while True:
            data = sender.recv(2048)
            if data:
                total_data += data
            else:
                if total_data:
                    break
                else:
                    return False 
    except Exception as e:
        print('recv failed')
    finally:
        sender.recv_buff.put(total_data)
        # print(f'{total_data} received from {sender}')
        return True


IP = 'localhost'
PORT = 1234

clients = set()
senders = set()

server = Client(socket.AF_INET, socket.SOCK_STREAM)

server.setblocking(False)
server.bind((IP, PORT))
server.listen()

while True:
    print('Clients:', *clients, sep='\n')

    senders, _, broken_clients = select.select(clients | {server}, [], clients)

    for waiting_socket in senders:
        if waiting_socket == server:
            handle_new_connection(server, clients)
        else:
            success_receive = handle_sender(waiting_socket)
            if success_receive:
                broadcast_message(waiting_socket, clients)
            else:
                broken_clients.append(waiting_socket)
    
    for receiver in clients:
        if not receiver.send_buff.empty():
            handle_receiver(receiver)

    for broken_socket in broken_clients:
        clients.remove(broken_socket)
        notify_clients(broken_socket, clients, 0)
        broken_socket.close()
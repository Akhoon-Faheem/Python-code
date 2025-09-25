# importing modules
import socket
import select

#seting constants
Header_length = 10
Ip = '127.0.0.1'
port = 1234

#creating socket and setting its prop
server_sock =socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server_sock.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)

#binding socket and make it listen
server_sock.bind((Ip,port))
server_sock.listen()
print(f'server is listening on Ip {Ip} and port {port}')

#creating list for select to monitor and keep record of clients in dict
socket_list = [server_sock]
clients ={}

#creating function for recieving message
def recv_msg(client_socket):
    try:
        msg_header = client_socket.recv(Header_length)
        if not len(msg_header):
            return False
        msg_length = int(msg_header.decode('utf-8').strip())
        x = client_socket.recv(msg_length)
        return {'header': msg_header, 'data':x}
    except:
        return False
    
#main loop
while True:
    read_sockets, _ ,exception_sockets = select.select(socket_list,[],socket_list)
    for notified_socket in read_sockets:
        if notified_socket == server_sock:
            client_socket, addr = server_sock.accept()
            print('CONNECTION ESTABLISHED')
            user = recv_msg(client_socket)

             # that is user disconects before  abruptly sending initials
            if  user is False :
                 continue
            socket_list.append(client_socket)
            print('\n')
            clients[client_socket] = user
            print(f'accepted new connection from {addr[0]}: {addr[1]} username: {user["data"].decode("utf-8")}')
            #user[data] is username
        else:
            messg = recv_msg(notified_socket)
            if messg is False: #handling for client disconnection
                print(f'closed connection from :{ clients[notified_socket]["data"].decode("utf-8")}')
                socket_list.remove(notified_socket)
                del clients[notified_socket]
                continue

            user = clients[notified_socket] # retrieving user info , alredy stored
            print(f'recieved msg from {user["data"].decode("utf-8")} : {messg["data"].decode("utf-8")}')
            
            # bRoadcating the message to other clients
            print('here we are broadcasting the messg to clients')
            print('---------------------------')
            for client_socket in clients:
                if client_socket != notified_socket:
                    print('--- data  sent to Broadcast------------------')
                    client_socket.send(user['header'] + user['data']+ messg['header']+ messg['data'])

                    
    # remove sockets with any errors in erroneous socket list
    for notified_socket in exception_sockets:
        socket_list.remove(notified_socket)
        del clients[notified_socket]
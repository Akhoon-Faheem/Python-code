# importing modules
import socket
import errno
import sys

#seting constants
Header_length = 10
Ip = '127.0.0.1'
port = 1234
my_username = input('please enter your user name: ')
username1 =my_username

#starting socket 
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((Ip, port))

#making socket a responsive
client_socket.setblocking(False)

#when connection establish, send username to server as first message
username = my_username.encode('utf-8')
username_header = f"{len(username):<{Header_length}}".encode('utf-8')
client_socket.send(username_header + username)

#main loop for recieving and sending to server
while True:
    message =input(f"{username1} type your message: > ")

    # message not empty we will send it
    if message:
        message = message.encode('utf-8')
        message_header = f'{len(message):<{Header_length}}'.encode('utf-8')
        client_socket.send(message_header + message)
    
    # Now we want to RECIEVE message from server sent by other clients and print it

    # there might be more than one so we will loop over them
    # there could be no message as well
    
    try:
        while True:
            username_header = client_socket.recv(Header_length)
            if not len(username_header):
                print("sorry your connection is closed by server")
                sys.exit()
            
            # if mesg are being recved we need to process further

            username_length = int(username_header.decode('utf-8').strip())
           
            #recv the username
            username = client_socket.recv(username_length).decode('utf-8')
           
           
            #now doing same with message

            message_header = client_socket.recv(Header_length)
            message_length = int(message_header.decode('utf-8').strip())
            messsage = client_socket.recv(message_length).decode('utf-8')
            # print the message
            print('----------------')
            print(f'{username}:{messsage}')

            #in non blocking socket if message isn't there error will be raised

    except IOError as e:
        # errnoAgain and ErrnoWould indicates there is no message
        # for any other error we will use if condition
        if e.errno != errno.EAGAIN and e.errno != errno.EWOULDBLOCK: 
            print('Reading error : {}'.format(str(e)))
            sys.exit()
        # if only no message error, we'll continue to itterate
        continue
    # for any other exception besides IO error
    except Exception as e:
        print('Reading error : {}'.format(str(e)))
        sys.exit()
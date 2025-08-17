import socket

server_hostname = socket.gethostname()
server_host_ip_address = socket.gethostbyname(server_hostname)

server_port_address = 5050
server_socket_address = (server_host_ip_address, server_port_address)

buffer_len = 16
enc_format = 'utf-8'

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_socket.bind(server_socket_address)

server_socket.listen()
print('The server started listening..')

while True:
    client_socket, client_socket_address = server_socket.accept()

    print("The server is connected with: ", client_socket_address)
    
    while True:
        message_bytes = client_socket.recv(buffer_len)
        message = message_bytes.decode(enc_format)

        print("Length of the message: ", message)
        
        if message:
            message_len = int(message)
            message = client_socket.recv(message_len)
            message = message.decode(enc_format)
            
            if message == "Disconnect":
                client_socket.send("Goodbye. It was nice to serve you.".encode(enc_format))
                print("Terminating the connection connection with: ", client_socket_address)
                break
            else:
                print(message)
                client_socket.send("Message received.".encode(enc_format))
    client_socket.close()
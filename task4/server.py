import socket

server_hostname = socket.gethostname()
server_host_ip_address = socket.gethostbyname(server_hostname)
server_port_address = 5050
server_socket_address = (server_host_ip_address, server_port_address)

buffer_len = 16
enc_format = 'utf-8'
disconnect_flag = 'Disconnect'

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_socket.bind(server_socket_address)

server_socket.listen()
print('The server is listening..')

def salary_calculation(hours_worked):
    if hours_worked <= 40:
        return hours_worked * 200
    else:
        return 8000 + 300 * ( hours_worked - 40 )

while True:
    client_socket, client_socket_address = server_socket.accept()
    print("Connected to: ", client_socket_address)
    
    while True:
        message = client_socket.recv(buffer_len)
        message = message.decode(enc_format)
        
        if message:
            message_len = int(message)
            message = client_socket.recv(message_len)
            message = message.decode(enc_format)
            
            if message == disconnect_flag:
                client_socket.send("Goodbye. It was nice to serve you.".encode(enc_format))
                print("Terminating the connection connection with: ", client_socket_address)
                break
            else:
                if message.isnumeric():
                    salary = salary_calculation(int(message))
                    client_socket.send(str(salary).encode(enc_format))
                else:
                    client_socket.send("invalid input".encode(enc_format))
    client_socket.close()

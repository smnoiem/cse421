import socket

client_hostname = socket.gethostname()
client_host_ip_address = socket.gethostbyname(client_hostname)
server_port_address = 5050
server_socket_address = (client_host_ip_address, server_port_address)

enc_format = 'utf-8'
buffer_len = 16
disconnect_flag = 'Disconnect'

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client_socket.connect(server_socket_address)

def send_message_from_client(message):

    message = message.encode(enc_format)

    message_len = str(len(message)).encode(enc_format)
    message_len += b" "*(buffer_len - len(message_len)) #padding with spaces
    
    client_socket.send(message_len)
    client_socket.send(message)

    # receive the response
    message = client_socket.recv(buffer_len)
    message = message.decode(enc_format)
    
    if message.isnumeric():
        salary = int(message)
        print("Total salary: ", salary)
    else:
        print("Server response: ", message)

while True:
    prompt = input('enter total work hours: ')
    if prompt == disconnect_flag:
        send_message_from_client(disconnect_flag)
        break
    else:
        send_message_from_client(prompt)
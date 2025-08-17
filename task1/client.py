import socket

client_hostname = socket.gethostname()
client_ip_address = socket.gethostbyname(client_hostname)

# print(client_ip_address)
# exit()

server_port_address = 5050

server_socket_address = (client_ip_address, server_port_address)

enc_format = 'utf-8'
buffer_len = 16

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client_socket.connect(server_socket_address)

def send_message_from_client(message):

    message = message.encode(enc_format)

    message_len = str(len(message)).encode(enc_format)
    message_len += b" "*(buffer_len - len(message_len)) #padding with spaces
    
    client_socket.send(message_len)
    client_socket.send(message)
    
    response_message = client_socket.recv(2048).decode(enc_format)
    print("Server response message: ", response_message)
    
send_message_from_client(f"Client's ip address is {client_ip_address} and client's name is {client_hostname}")
send_message_from_client("Disconnect")
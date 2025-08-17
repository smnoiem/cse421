import socket

hostname = socket.gethostname()
host = socket.gethostbyname(hostname)
server_port = 5050
server_socket_address = (host, server_port)
enc_format = 'utf-8'
buffer_len = 16
disconnect_flag = 'End'

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(server_socket_address)

def send_msg(msg):
    msg = msg.encode(enc_format)
    msg_len = str(len(msg)).encode(enc_format)
    msg_len += b" "*(buffer_len - len(msg_len)) #padding with spaces
    
    client.send(msg_len)
    client.send(msg)
    
    response_msg = client.recv(2048).decode(enc_format)
    print("Server response msg: ", response_msg)

while True:
    prompt = input('enter total hours worked: ')
    if prompt == disconnect_flag:
        send_msg(disconnect_flag)
        break
    else:
        send_msg(prompt)
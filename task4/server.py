import socket

hostname = socket.gethostname()
host = socket.gethostbyname(hostname)
port = 5050
server_socket_address = (host, port)
buffer_len = 16
enc_format = 'utf-8'
disconnect_flag = 'End'

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(server_socket_address)

server.listen()
print('The server is listening..')

def calculate_salary(total_hours):
    total_hours = int(total_hours)
    if total_hours <= 40:
        return total_hours * 200
    else:
        return 8000 + (total_hours-40) * 300

while True:
    client, client_socket_address = server.accept()
    print("Connected to: ", client_socket_address)
    
    while True:
        msg_len = client.recv(buffer_len)
        msg_len = msg_len.decode(enc_format)
        
        if msg_len:
            msg_len = int(msg_len)
            msg = client.recv(msg_len)
            msg = msg.decode(enc_format)
            
            if msg == disconnect_flag:
                client.send("Goodbye. It was nice to serve you.".encode(enc_format))
                print("Terminating the connection connection with: ", client_socket_address)
                break
            else:
                if msg.isnumeric():
                    salary = calculate_salary(msg)
                    client.send(str(salary).encode(enc_format))
                else:
                    client.send("invalid input".encode(enc_format))
    client.close()

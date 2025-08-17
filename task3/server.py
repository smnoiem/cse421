import socket
import threading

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

def count_vowels(msg):
    vowels = "AEIOUaeiou"
    count = 0
    for i in msg:
        if i in vowels:
            count += 1
    return count

def handle_clients(client, client_socket_address):
    print("Connected to: ", client_socket_address)
    
    while True:
        msg_len = client.recv(buffer_len)
        msg_len = msg_len.decode(enc_format)
        print("Length of the message: ", msg_len)
        
        if msg_len:
            msg_len = int(msg_len)
            msg = client.recv(msg_len)
            msg = msg.decode(enc_format)
            
            if msg == disconnect_flag:
                client.send("Goodbye. It was nice to serve you.".encode(enc_format))
                print("Terminating the connection connection with: ", client_socket_address)
                break
            else:
                vowel_count = count_vowels(msg)
                
                if vowel_count == 0:
                    client.send("Not enough vowels.".encode(enc_format))
                elif vowel_count <= 2:
                    client.send("Enough vowels I guess".encode(enc_format))
                else:
                    client.send("Too many vowels".encode(enc_format))
    client.close()

while True:
    client, client_socket_address = server.accept()
    thread = threading.Thread(target=handle_clients, args=(client, client_socket_address))
    thread.start()
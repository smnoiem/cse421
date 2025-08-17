import socket
import threading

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

def find_and_count_vowels(message):
    all_vowels = "AEIOUaeiou"
    count = 0
    for i in message:
        if i in all_vowels:
            count += 1
    return count

def handle_clients(client_socket, client_socket_address):
    thread_id = threading.current_thread().ident

    print("Connected to: ", client_socket_address, " running in thread: ", thread_id)
    
    while True:
        message = client_socket.recv(buffer_len)
        message = message.decode(enc_format)
        
        if message:
            message_len = int(message)
            print("Length of the message: ", message_len, " running in thread: ", thread_id)

            message = client_socket.recv(message_len)
            message = message.decode(enc_format)
            
            if message == disconnect_flag:
                client_socket.send("Goodbye. It was nice to serve you.".encode(enc_format))
                print("Terminating the connection connection with: ", client_socket_address, " running in thread: ", thread_id)
                break
            else:
                vowel_count = find_and_count_vowels(message)
                
                if vowel_count == 0:
                    client_socket.send("Not enough vowels.".encode(enc_format))
                elif vowel_count <= 2:
                    client_socket.send("Enough vowels I guess".encode(enc_format))
                else:
                    client_socket.send("Too many vowels".encode(enc_format))
    client_socket.close()
    return

while True:

    client_socket, client_socket_address = server_socket.accept()

    thread_instance = threading.Thread(target=handle_clients, args=(client_socket, client_socket_address))
    thread_instance.start()
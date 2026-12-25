import socket
import threading

def handle_bot(client_socket, address):
    print(f"[+] New bot connected from {address[0]}:{address[1]}")
    try:
        client_socket.send(b"C2 Server Connected...\n")
        while True:
            data = client_socket.recv(1024)
            if not data:
                break
    except ConnectionResetError:
        pass
    print(f"[-] Bot {address[0]} disconnected.")
    client_socket.close()

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(("0.0.0.0", 8080))
    server.listen(5)
    print("[*] Bot Server listening on port 8080...")

    while True:
        client_sock, addr = server.accept()
        bot_thread = threading.Thread(target=handle_bot, args=(client_sock, addr))
        bot_thread.start()

if __name__ == "__main__":
    start_server()

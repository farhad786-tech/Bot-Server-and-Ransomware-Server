import socket
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.serialization import load_pem_public_key

def run_secure_client():
    symmetric_key = b"SecureAESKey789"

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(("192.168.56.104", 9991))

    # 1. Receive the Server's Public RSA Key
    pem_data = b""
    while True:
        chunk = s.recv(1024)
        if not chunk:
            break
        pem_data += chunk
    s.close()

    public_key = load_pem_public_key(pem_data)

    # 2. Encrypt our local key using the Server's Public Key
    encrypted_key = public_key.encrypt(
        symmetric_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    # 3. Transmit the encrypted payload back to the server
    s2 = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s2.connect(("192.168.56.104", 9991))
    s2.sendall(encrypted_key)
    s2.close()
    print("[+] Encrypted key payload delivered to server securely.")

if __name__ == "__main__":
    run_secure_client()

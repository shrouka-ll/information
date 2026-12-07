import socket
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization

HOST, PORT = "0.0.0.0", 5050  # 0.0.0.0 = اقبل اتصال من أي جهاز على الشبكة


def oaep():
    return padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None,  )


private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
public_pem = private_key.public_key().public_bytes(
    serialization.Encoding.PEM,
    serialization.PublicFormat.SubjectPublicKeyInfo,
)

s = socket.socket()
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind((HOST, PORT))
s.listen(5)
print(f"Waiting on port {PORT}...")

while True:
    conn, addr = s.accept()
    print("Connected from:", addr)
    try:
        conn.settimeout(60)
        conn.send(public_pem)
        data = conn.recv(4096)
        plain = private_key.decrypt(data, oaep())
        print("Encrypted:", data.hex()[:60], "...")
        print("Decrypted:", plain.decode())
    except Exception as e:
        print("Error:", e)
    finally:
        conn.close()
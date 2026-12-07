import socket
import sys
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes, serialization

# الاستخدام: python sender.py 192.168.1.20
HOST = sys.argv[1] if len(sys.argv) > 1 else input("Receiver IP: ")
PORT = 5000


def oaep():
    return padding.OAEP(
        mgf=padding.MGF1(algorithm=hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None,
    )


s = socket.socket()
s.connect((HOST, PORT))

public_key = serialization.load_pem_public_key(s.recv(4096))

message = input("Message: ")
ct = public_key.encrypt(message.encode(), oaep())
s.send(ct)
print("Sent encrypted message.")

s.close()
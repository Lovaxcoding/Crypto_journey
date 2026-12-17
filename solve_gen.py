from pwn import *
import json
import base64
import codecs
from Crypto.Util.number import long_to_bytes

HOST = "socket.cryptohack.org"
PORT = 13377

r = remote(HOST, PORT)

def recv_json():
    line = r.recvline().strip()
    return json.loads(line.decode())

def send_json(obj):
    r.sendline(json.dumps(obj).encode())

def decode_value(enc_type, value):
    if enc_type == "base64":
        return base64.b64decode(value).decode()

    elif enc_type == "hex":
        return bytes.fromhex(value).decode()

    elif enc_type == "rot13":
        return codecs.decode(value, "rot_13")

    elif enc_type == "bigint":
        # value est une chaîne hexadécimale, ex: "0x48454c4c4f"
        return long_to_bytes(int(value, 16)).decode()

    elif enc_type == "utf-8":
        # value est une liste d'entiers ASCII/Unicode
        return "".join(chr(c) for c in value)

    else:
        raise ValueError(f"Encodage inconnu : {enc_type}")

for i in range(100):
    data = recv_json()
    enc_type = data["type"]
    encoded = data["encoded"]

    decoded = decode_value(enc_type, encoded)

    print(f"[{i+1:03d}] {enc_type:6s} -> {decoded}")

    send_json({"decoded": decoded})

# Le serveur renvoie le flag après le 100e niveau
print(recv_json())

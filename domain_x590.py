from cryptography.hazmat.primitives import serialization
import hashlib, base64

CHEMIN = "RSA/transparency_afff0345c6f99bf80eab5895458d8eab.pem"

with open(CHEMIN, "rb") as f:
    pub = serialization.load_pem_public_key(f.read())   # ← loader correct

# DER de la SubjectPublicKeyInfo (la structure standard "SPKI")
spki_der = pub.public_bytes(
    encoding=serialization.Encoding.DER,
    format=serialization.PublicFormat.SubjectPublicKeyInfo,
)

spki_sha256 = hashlib.sha256(spki_der).digest()

print("SHA-256 (hex)     :", spki_sha256.hex())
print("SHA-256 (base64)  :", base64.b64encode(spki_sha256).decode())
print("SHA-256 (base64url):",
      base64.urlsafe_b64encode(spki_sha256).rstrip(b"=").decode())
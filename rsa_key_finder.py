from Crypto.PublicKey import RSA

with open("./RSA/transparency_afff0345c6f99bf80eab5895458d8eab.pem", "rb") as fichier:
    donnees_cle = fichier.read()
    cle = RSA.import_key(donnees_cle)
    
print("modulus = ", cle.n)

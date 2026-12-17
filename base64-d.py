import base64


codes = '72bca9b68fc16ac7beeb8f849dca1d8a783e8acf9679bf9269f7bf'

text = bytes.fromhex(codes)
print("[+] Here is your flag : " + str(base64.b64encode(text)))

import jwt

data = {'username': 'AAAA', 'admin': True}

encode_data = jwt.encode(data, "secret", algorithm='HS256')
#decoded = jwt.decode(encoded, options={"verify_signature": False})
print(encode_data)
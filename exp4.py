message = input("Enter message: ")
key = input("Enter secret key: ")

encrypted = ""

for i in range(len(message)):
    encrypted += chr(ord(message[i]) ^ ord(key[i % len(key)]))

print("Encrypted data:", encrypted.encode().hex())

decrypted = ""

for i in range(len(encrypted)):
    decrypted += chr(ord(encrypted[i]) ^ ord(key[i % len(key)]))

print("Decrypted message:", decrypted)

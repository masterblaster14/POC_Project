from Crypto.Cipher import AES
import base64

key = b"MYSECUREAESKEY12"  # EXACT same key
plaintext = "BTC=0.25, ETH=1.5"

# PKCS7 padding
pad_len = 16 - (len(plaintext) % 16)
plaintext_padded = plaintext + chr(pad_len) * pad_len

cipher = AES.new(key, AES.MODE_ECB)
encrypted = cipher.encrypt(plaintext_padded.encode())

encrypted_b64 = base64.b64encode(encrypted).decode()
print("Encrypted:", encrypted_b64)

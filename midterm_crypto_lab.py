# midterm_crypto.py
# Author: Luka Khizanishvili
# Applied Cryptography Midterm (Weeks 1–4)

from cryptography.hazmat.primitives import hashes, hmac, serialization
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.backends import default_backend
import os

print("\n🔐 Applied Cryptography Midterm – Python Implementation\n")

# ============================================
# Task 1 – AES Encryption / Decryption
# ============================================

# Create secret.txt equivalent
plaintext = b"This file contains top secret information."
key = os.urandom(16)  # 128-bit key
iv = os.urandom(16)

# Encrypt
cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
encryptor = cipher.encryptor()

# Padding (must be multiple of 16 bytes)
pad_len = 16 - (len(plaintext) % 16)
padded = plaintext + bytes([pad_len] * pad_len)
ciphertext = encryptor.update(padded) + encryptor.finalize()

with open("secret.enc", "wb") as f:
    f.write(ciphertext)

# Decrypt
cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
decryptor = cipher.decryptor()
decrypted = decryptor.update(ciphertext) + decryptor.finalize()
unpadded = decrypted[:-decrypted[-1]]

print("Task 1 ✅ AES Encryption/Decryption successful!")
print("Decrypted message:", unpadded.decode(), "\n")

# ============================================
# Task 2 – ECC Signature Generation / Verification
# ============================================

# Generate ECC private & public key
private_key = ec.generate_private_key(ec.SECP256R1(), default_backend())
public_key = private_key.public_key()

message = b"Elliptic Curves are efficient."

# Sign message
signature = private_key.sign(message, ec.ECDSA(hashes.SHA256()))

# Verify signature
try:
    public_key.verify(signature, message, ec.ECDSA(hashes.SHA256()))
    print("Task 2 ✅ ECC Signature Verified successfully!\n")
except Exception as e:
    print("❌ ECC Verification failed:", e)

# Save keys
with open("ecc_private.pem", "wb") as f:
    f.write(private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.TraditionalOpenSSL,
        encryption_algorithm=serialization.NoEncryption()
    ))
with open("ecc_public.pem", "wb") as f:
    f.write(public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    ))

# ============================================
# Task 3 – Hashing & HMAC
# ============================================

data = b"Never trust, always verify."

# SHA-256 hash
digest = hashes.Hash(hashes.SHA256())
digest.update(data)
hash_value = digest.finalize()
print("Task 3A ✅ SHA-256 Hash:", hash_value.hex(), "\n")

# HMAC using SHA-256
h = hmac.HMAC(b"secretkey123", hashes.SHA256())
h.update(data)
hmac_value = h.finalize()
print("Task 3B ✅ HMAC:", hmac_value.hex(), "\n")

# Integrity check
tampered_data = b"Never trust, always verifx."
try:
    h2 = hmac.HMAC(b"secretkey123", hashes.SHA256())
    h2.update(tampered_data)
    h2.verify(hmac_value)
    print("Task 3C ❌ Integrity not detected (unexpected)")
except Exception:
    print("Task 3C ✅ Integrity check works – data modified!\n")

# ============================================
# Task 4 – Diffie-Hellman Key Exchange Simulation
# ============================================

# Simulate DH using small prime numbers
p = 23  # prime
g = 5   # generator

# Alice's private/public
a = 6
A = pow(g, a, p)

# Bob's private/public
b = 15
B = pow(g, b, p)

# Shared secret
shared_Alice = pow(B, a, p)
shared_Bob = pow(A, b, p)

print("Task 4A ✅ Diffie-Hellman Key Exchange:")
print("  p =", p)
print("  g =", g)
print("  Alice public key =", A)
print("  Bob public key =", B)
print("  Shared key (Alice) =", shared_Alice)
print("  Shared key (Bob) =", shared_Bob)
print("  Keys match:", shared_Alice == shared_Bob, "\n")

print("Task 4B 💬 DH is used in TLS handshakes and Signal protocol for secure key exchange.")
print("\n✅ All tasks completed successfully!")

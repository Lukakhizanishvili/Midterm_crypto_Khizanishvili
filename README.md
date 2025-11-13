# 🔐 Applied Cryptography – Midterm (Weeks 1–4)

**Author:** Luka Khizanishvili  
**Course:** Applied Cryptography  
**Tools Used:** Python (cryptography library)

---

## 📘 Overview

This project contains Python implementations for all **Week 1–4 Midterm Lab Exam tasks**, including:

1. AES Encryption / Decryption  
2. ECC Signature Generation / Verification  
3. Hashing & HMAC Integrity Check  
4. Diffie-Hellman Key Exchange Simulation  

All operations are implemented using the `cryptography` Python library.

---

## 🧩 Task 1 – AES Encryption & Decryption

### Description
Encrypt and decrypt a text file using **AES-128-CBC** mode.

### Implementation
The script generates a 128-bit random key and IV, encrypts the plaintext, saves it as `secret.enc`, then decrypts it to verify correctness.

### Code Snippet
```python
cipher = Cipher(algorithms.AES(key), modes.CBC(iv))
encryptor = cipher.encryptor()
ciphertext = encryptor.update(padded) + encryptor.finalize()

decryptor = cipher.decryptor()
decrypted = decryptor.update(ciphertext) + decryptor.finalize()
# Midterm_crypto_Khizanishvili

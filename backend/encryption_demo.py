from cryptography.fernet import Fernet

# 1. GENERATE A KEY
# The key is like a password used to lock (encrypt) and unlock (decrypt) the message.
# In a real application, this key should be stored securely and never shared.
key = Fernet.generate_key()
cipher_suite = Fernet(key)

print(f"Generated Key: {key.decode()}\n")

# 2. THE MESSAGE
# This represents sensitive data, like a student's personal ID or a private note.
original_message = "This is a confidential message for the Admission System."
print(f"Original Message: {original_message}")

# 3. ENCRYPTION LOGIC
# We convert the message to bytes and then verify it using the key.
# Result: A scrambled string that is unreadable without the key.
encrypted_message = cipher_suite.encrypt(original_message.encode())
print(f"Encrypted Message (Ciphertext): {encrypted_message.decode()}")

# 4. DECRYPTION LOGIC
# We use the same key to unlock the message.
# If the key is correct, we get the original text back.
decrypted_message = cipher_suite.decrypt(encrypted_message).decode()
print(f"Decrypted Message: {decrypted_message}")

# Verification
if original_message == decrypted_message:
    print("\nSUCCESS: The logical flow of Encryption -> Decryption is verified.")
else:
    print("\nERROR: Decryption failed.")

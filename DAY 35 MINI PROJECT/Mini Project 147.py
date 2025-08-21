#File Encryption & Decryption Tool

import os

def xor_cipher(data, key):
    """Simple XOR cipher for encryption/decryption"""
    return bytes([b ^ key for b in data])

def encrypt_file(source_file, key=123):
    if not os.path.exists(source_file):
        print(f"❌ Source file '{source_file}' not found.")
        return
    dest_file = source_file + ".bin"
    try:
        with open(source_file, "rb") as f:
            data = f.read()
        encrypted_data = xor_cipher(data, key)
        with open(dest_file, "wb") as f:
            f.write(encrypted_data)
        print(f"✅ File encrypted: {dest_file}")
    except Exception as e:
        print(f"❌ Error: {e}")

def decrypt_file(encrypted_file, key=123):
    if not os.path.exists(encrypted_file):
        print(f"❌ Encrypted file '{encrypted_file}' not found.")
        return
    if not encrypted_file.endswith(".bin"):
        print("❌ Invalid file type for decryption. Must end with .bin")
        return
    dest_file = encrypted_file.replace(".bin", "_decrypted")
    try:
        with open(encrypted_file, "rb") as f:
            data = f.read()
        decrypted_data = xor_cipher(data, key)
        with open(dest_file, "wb") as f:
            f.write(decrypted_data)
        print(f"✅ File decrypted: {dest_file}")
    except Exception as e:
        print(f"❌ Error: {e}")

# Simple menu
if __name__ == "__main__":
    while True:
        print("\n--- File Encryption & Decryption Tool ---")
        print("1. Encrypt File")
        print("2. Decrypt File")
        print("3. Exit")
        choice = input("Choose an option: ")
        
        if choice == "1":
            src = input("Enter source filename: ")
            encrypt_file(src)
        elif choice == "2":
            src = input("Enter encrypted filename (.bin): ")
            decrypt_file(src)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.")

import json
import os
import getpass
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from hashlib import sha256
import base64

# ---------------- AES Encryption Helpers ----------------
def pad(s):
    pad_len = AES.block_size - len(s) % AES.block_size
    return s + pad_len * chr(pad_len)

def unpad(s):
    pad_len = ord(s[-1])
    return s[:-pad_len]

def encrypt(data, key):
    data = pad(data)
    iv = get_random_bytes(AES.block_size)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    encrypted = cipher.encrypt(data.encode())
    return base64.b64encode(iv + encrypted).decode()

def decrypt(enc_data, key):
    enc_data = base64.b64decode(enc_data)
    iv = enc_data[:AES.block_size]
    encrypted = enc_data[AES.block_size:]
    cipher = AES.new(key, AES.MODE_CBC, iv)
    return unpad(cipher.decrypt(encrypted).decode())

def derive_key(master_password):
    return sha256(master_password.encode()).digest()

# ---------------- Load/Save Data ----------------
FILENAME = "passwords.json"

def load_data(master_password):
    if not os.path.exists(FILENAME):
        return []
    with open(FILENAME, "r") as f:
        enc_data = json.load(f)["data"]
    key = derive_key(master_password)
    decrypted = decrypt(enc_data, key)
    return json.loads(decrypted)

def save_data(master_password, data):
    key = derive_key(master_password)
    enc_data = encrypt(json.dumps(data), key)
    with open(FILENAME, "w") as f:
        json.dump({"data": enc_data}, f)

# ---------------- Password Manager Functions ----------------
def add_credential(data, service, username, password):
    data.append({"service": service, "username": username, "password": password})

def retrieve_credential(data, service):
    for entry in data:
        if entry['service'].lower() == service.lower():
            return entry
    return None

def delete_credential(data, service):
    for i, entry in enumerate(data):
        if entry['service'].lower() == service.lower():
            del data[i]
            return True
    return False

def search_credentials(data, keyword):
    return [entry for entry in data if keyword.lower() in entry['service'].lower()]

# ---------------- Main Program ----------------
def main():
    master_password = input("Enter master password: ")
    try:
        data = load_data(master_password)
    except:
        print("Wrong password or file is corrupted!")
        return

    while True:
        print("\nOptions: add, retrieve, delete, search, exit")
        choice = input("Choose option: ").lower()

        if choice == "add":
            service = input("Service: ")
            username = input("Username: ")
            password = input("Password: ")
            add_credential(data, service, username, password)
            save_data(master_password, data)
            print("Credential added.")

        elif choice == "retrieve":
            service = input("Service: ")
            entry = retrieve_credential(data, service)
            if entry:
                print(f"Username: {entry['username']}, Password: {entry['password']}")
            else:
                print("Not found.")

        elif choice == "delete":
            service = input("Service: ")
            if delete_credential(data, service):
                save_data(master_password, data)
                print("Deleted successfully.")
            else:
                print("Not found.")

        elif choice == "search":
            keyword = input("Keyword: ")
            results = search_credentials(data, keyword)
            if results:
                for r in results:
                    print(f"{r['service']}: {r['username']} / {r['password']}")
            else:
                print("No matches found.")

        elif choice == "exit":
            print("Exiting Password Manager.")
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
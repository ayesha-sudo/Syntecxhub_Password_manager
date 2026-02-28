Password Manager

A simple and secure local password manager built with Python that allows users to safely store, retrieve, delete, and search their credentials. All passwords are encrypted on disk using AES encryption, and access is protected by a master password.

Features

Add passwords: Store credentials for websites, apps, or services.

Retrieve passwords: Easily get stored credentials when needed.

Delete passwords: Remove unwanted credentials.

Search passwords: Find entries by service name or keyword.

Master password protection: Only users with the master password can access stored credentials.

Secure local storage: All data is encrypted using AES-256 and saved in an encrypted JSON file.

How It Works

On first run, the program asks for a master password, which is used to encrypt all credentials.

Credentials are stored in a JSON file, but the file is fully encrypted.

Users can add, retrieve, delete, or search credentials via a simple command-line interface (CLI).

All data remains encrypted on disk, ensuring that even if someone accesses the file, they cannot read your passwords without the master password.

Getting Started
Requirements

Python 3.x

PyCryptodome library

Install PyCryptodome
python -m pip install pycryptodome
Run the Program
python password_manager.py

Enter a master password

Choose an option: add, retrieve, delete, search, or exit

Security Notes

Never forget your master password. Without it, your data cannot be recovered.

Recommended to use a strong master password: at least 10 characters with letters, numbers, and symbols.

Future Improvements

Auto-generate strong passwords.

Copy credentials to clipboard.

GUI interface for easier usage.

Multi-user support.

# Password Manager

A Python-based Password Manager application developed using Tkinter, SQLite, and Fernet encryption. This application allows users to generate secure passwords, save website credentials, and retrieve stored passwords through a simple graphical user interface.

## Features

- **Password Generation:** Generates random 10-character passwords using Python's `secrets` module.
- **Secure Storage:** Stores website credentials in an SQLite database.
- **Password Encryption:** Uses Fernet symmetric encryption to encrypt passwords before storing them.
- **Password Search:** Searches for saved credentials using the website name and retrieves the decrypted password.
- **Graphical User Interface:** Provides a simple and user-friendly interface using Tkinter.

## Technologies Used

- Python
- Tkinter
- SQLite
- Cryptography (Fernet)
- Secrets Module
- String Module

## Project Structure

```text
Password-Manager/
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Navigate to the project directory:

   ```bash
   cd Password-Manager
   ```

3. Install the required dependency:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:

   ```bash
   python main.py
   ```

## How to Use

1. Enter a website name and email address.
2. Enter a password or click the **Generate** button to generate a random password.
3. Click **Save** to store the credentials.
4. Enter the website name and click **Search** to retrieve the saved email and decrypted password.

## Security

- Passwords are encrypted using Fernet before being stored in the SQLite database.
- The encryption key is generated locally and stored in `key.key`.
- The encryption key and database files are excluded from GitHub using `.gitignore`.
- Keep a secure backup of the encryption key. Losing the key prevents decryption of stored passwords.

## Author

**Arathi P. R.**

B.Tech Computer Science and Engineering Graduate
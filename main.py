import sqlite3
import tkinter
from tkinter import messagebox
import secrets
import string
from cryptography.fernet import Fernet
import os

characters = string.ascii_lowercase+string.ascii_uppercase + string.digits + string.punctuation
def generate_password():
    words=""
    for i in range(10):
        word=secrets.choice(characters)
        words+=word
    password_entry.delete(0, tkinter.END)
    password_entry.insert(0, words)




window = tkinter.Tk()
window.title("PassWord Manager")


website_label=tkinter.Label(text="Website :")
website_label.grid(row=1, column=0)


email_label=tkinter.Label(text="Email :")
email_label.grid(row=2, column=0)


password_label=tkinter.Label(text="Password :")
password_label.grid(row=3, column=0)




website_entry=tkinter.Entry(width=50)
website_entry.grid(row=1, column=1)



email_entry=tkinter.Entry(width=50)
email_entry.grid(row=2, column=1)



password_entry=tkinter.Entry(width=50,show="*")
password_entry.grid(row=3, column=1)



connection=sqlite3.connect("password_manager.db")
print(os.path.abspath("password_manager.db"))
cursor = connection.cursor()

def save_button():
    website=website_entry.get()
    email=email_entry.get()
    password=password_entry.get()
    encrypted_password = encrypt(password)

    if website=="":
        messagebox.showerror("Error", "Please enter a website")
    elif email=="":
        messagebox.showerror("Error", "Please enter a email")
    elif password=="":
        messagebox.showerror("Error", "Please enter a password")
    else:
        cursor.execute(
        "INSERT INTO credentials (website, email, password) VALUES (?, ?, ?)",
        (website, email, encrypted_password)
        )

        website_entry.delete(0, tkinter.END)
        email_entry.delete(0, tkinter.END)
        password_entry.delete(0, tkinter.END)
        connection.commit()
        cursor.execute("SELECT COUNT(*) FROM credentials")
        print("Records in database:", cursor.fetchone()[0])
        print("Database location:", os.path.abspath("password_manager.db"))
        messagebox.showinfo("Success", "All fields have been saved")


def search_password():
    website=website_entry.get()
    cursor.execute(
        "SELECT * FROM credentials WHERE website = ?",
        (website,)
    )
    result = cursor.fetchone()
    if result is None:
        messagebox.showerror("Error", "Website not found")
    else:
        decrypted_password = decrypt(result[3])
        messagebox.showinfo("Success", f"Email:{result[2]},Password:{decrypted_password}")


def generate_key():
    key=Fernet.generate_key()
    with open("key.key", "wb") as file:
        file.write(key)

def load_key():
    with open("key.key", "rb") as file:
        key=file.read()
        return key

def get_key():
    if os.path.exists("key.key"):
        key = load_key()
    else:
        generate_key()
        key = load_key()
    return key


key = get_key()
fr_obj=Fernet(key)


def encrypt(words):
    words_byte=words.encode()
    text_encrypt=fr_obj.encrypt(words_byte)
    return text_encrypt

def decrypt(text_encrypt):
    text_=fr_obj.decrypt(text_encrypt)
    text_decrypt=text_.decode()
    return text_decrypt

generate_button=tkinter.Button(text="Generate", command=generate_password)
generate_button.grid(row=3, column=2)

save_button=tkinter.Button(text="Save", command=save_button)
save_button.grid(row=4, column=1,columnspan=3)

search_button=tkinter.Button(text="Search", command=search_password)
search_button.grid(row=5, column=1,columnspan=3)

cursor.execute("""
CREATE TABLE IF NOT EXISTS credentials(
    id INTEGER PRIMARY KEY,
    website TEXT NOT NULL,
    email TEXT NOT NULL,
    password TEXT NOT NULL
)
""")

connection.commit()

#cursor.execute("SELECT * FROM credentials")
#results = cursor.fetchall()
#print(results)



connection.commit()
window.mainloop()


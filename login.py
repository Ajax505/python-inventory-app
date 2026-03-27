import tkinter as tk
from tkinter import messagebox
import json
import subprocess

# -------- LOAD USERS --------
try:
    with open("users.json", "r") as f:
        users = json.load(f)
except:
    users = {}

# -------- SAVE USERS --------
def save_users():
    with open("users.json", "w") as f:
        json.dump(users, f)

# -------- REGISTER FUNCTION --------
def register():
    username = username_entry.get()
    password = password_entry.get()

    if username in users:
        messagebox.showerror("Error", "User already exists")
    else:
        users[username] = password
        save_users()
        messagebox.showinfo("Success", "Account created!")

# -------- LOGIN FUNCTION --------
def login():
    username = username_entry.get()
    password = password_entry.get()

    if username in users and users[username] == password:
        messagebox.showinfo("Success", "Login successful")
        root.destroy()
        subprocess.Popen(["python", "main.py", username])
    else:
        messagebox.showerror("Error", "Invalid login details")

# -------- GUI --------
root = tk.Tk()
root.title("Login")
root.geometry("300x300")

tk.Label(root, text="Login / Register", font=("Arial", 16)).pack(pady=10)

username_entry = tk.Entry(root)
username_entry.pack(pady=5)
username_entry.insert(0, "Username")

password_entry = tk.Entry(root, show="*")
password_entry.pack(pady=5)
password_entry.insert(0, "Password")

tk.Button(root, text="Login", command=login).pack(pady=5)
tk.Button(root, text="Register", command=register).pack(pady=5)

root.mainloop()
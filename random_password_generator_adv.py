import tkinter as tk
from tkinter import ttk, messagebox
import random
import string

# Function to generate password
def generate_password():
    length = length_entry.get()

    try:
        length = int(length)
        if length < 4:
            messagebox.showerror("Error", "Password length must be at least 4!")
            return
    except ValueError:
        messagebox.showerror("Error", "Enter a valid number for password length.")
        return

    chars = ""

    if letters_var.get():
        chars += string.ascii_letters
    if numbers_var.get():
        chars += string.digits
    if symbols_var.get():
        chars += string.punctuation

    exclude = exclude_entry.get()
    chars = ''.join(c for c in chars if c not in exclude)

    if not chars:
        messagebox.showerror("Error", "No character set selected!")
        return

    password = ''.join(random.choice(chars) for _ in range(length))

    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

# Copy to clipboard
def copy_password():
    pwd = password_entry.get()
    if pwd:
        app.clipboard_clear()
        app.clipboard_append(pwd)
        messagebox.showinfo("Copied", "Password copied to clipboard!")
    else:
        messagebox.showerror("Error", "Generate a password first.")

# GUI Design
app = tk.Tk()
app.title("Advanced Password Generator")
app.geometry("450x500")

tk.Label(app, text="Random Password Generator", font=("Arial", 18, "bold")).pack(pady=10)

# Password Length
tk.Label(app, text="Enter Password Length:").pack()
length_entry = tk.Entry(app)
length_entry.pack(pady=5)

# Checkboxes
letters_var = tk.BooleanVar(value=True)
numbers_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)

tk.Checkbutton(app, text="Include Letters (A-Z, a-z)", variable=letters_var).pack()
tk.Checkbutton(app, text="Include Numbers (0-9)", variable=numbers_var).pack()
tk.Checkbutton(app, text="Include Symbols (!@#$...)", variable=symbols_var).pack()

# Exclude characters
tk.Label(app, text="Exclude characters (optional):").pack(pady=5)
exclude_entry = tk.Entry(app)
exclude_entry.pack()

# Generate Button
tk.Button(app, text="Generate Password", command=generate_password,
          bg="lightblue").pack(pady=15)

# Output Box
tk.Label(app, text="Generated Password:").pack()
password_entry = tk.Entry(app, font=("Arial", 14), width=30)
password_entry.pack(pady=5)

# Copy Button
tk.Button(app, text="Copy to Clipboard", command=copy_password,
          bg="lightgreen").pack(pady=10)

app.mainloop()

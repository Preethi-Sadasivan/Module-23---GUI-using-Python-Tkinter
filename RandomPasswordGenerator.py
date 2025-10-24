import tkinter as tk
from tkinter import messagebox
import random
import string

def generate_password():
    try:
        length = int(entry_length.get())
        if length <= 0:
            raise ValueError
        
        characters = ""
        if var_uppercase.get():
            characters += string.ascii_uppercase
        if var_lowercase.get():
            characters += string.ascii_lowercase
        if var_digits.get():
            characters += string.digits
        if var_symbols.get():
            characters += string.punctuation
        
        if not characters:
            messagebox.showwarning("No Option Selected", "Please select at least one character type.")
            return
        
        password = "".join(random.choice(characters) for _ in range(length))
        entry_result.delete(0, tk.END)
        entry_result.insert(0, password)
    
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid password length.")

def copy_password():
    password = entry_result.get()
    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        messagebox.showinfo("Copied", "Password copied to clipboard!")
    else:
        messagebox.showwarning("Empty", "No password to copy!")

# Main window setup
root = tk.Tk()
root.title("Random Password Generator")
root.geometry("380x400")
root.config(bg="#f2f2f2")

# Title
label_title = tk.Label(root, text="🔐 Random Password Generator", font=("Arial", 14, "bold"), bg="#f2f2f2")
label_title.pack(pady=15)

# Password length
frame_length = tk.Frame(root, bg="#f2f2f2")
frame_length.pack(pady=5)
tk.Label(frame_length, text="Password Length:", font=("Arial", 11), bg="#f2f2f2").grid(row=0, column=0, padx=5, pady=5)
entry_length = tk.Entry(frame_length, width=10, font=("Arial", 11))
entry_length.grid(row=0, column=1, padx=5, pady=5)

# Checkboxes for character options
frame_options = tk.Frame(root, bg="#f2f2f2")
frame_options.pack(pady=10)

var_uppercase = tk.BooleanVar(value=True)
var_lowercase = tk.BooleanVar(value=True)
var_digits = tk.BooleanVar(value=True)
var_symbols = tk.BooleanVar(value=False)

tk.Checkbutton(frame_options, text="Uppercase (A-Z)", variable=var_uppercase, bg="#f2f2f2", font=("Arial", 10)).pack(anchor="w")
tk.Checkbutton(frame_options, text="Lowercase (a-z)", variable=var_lowercase, bg="#f2f2f2", font=("Arial", 10)).pack(anchor="w")
tk.Checkbutton(frame_options, text="Numbers (0-9)", variable=var_digits, bg="#f2f2f2", font=("Arial", 10)).pack(anchor="w")
tk.Checkbutton(frame_options, text="Symbols (!@#$...)", variable=var_symbols, bg="#f2f2f2", font=("Arial", 10)).pack(anchor="w")

# Generate button
btn_generate = tk.Button(root, text="Generate Password", command=generate_password, bg="#4CAF50", fg="white", font=("Arial", 11, "bold"))
btn_generate.pack(pady=10)

# Display generated password
entry_result = tk.Entry(root, width=30, font=("Arial", 12), justify="center")
entry_result.pack(pady=10)

# Copy button
btn_copy = tk.Button(root, text="Copy Password", command=copy_password, bg="#2196F3", fg="white", font=("Arial", 11, "bold"))
btn_copy.pack(pady=10)

# Run loop
root.mainloop()

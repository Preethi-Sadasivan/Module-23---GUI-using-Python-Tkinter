import tkinter as tk
from tkinter import messagebox

def submit_form():
    name = entry_name.get()
    address = text_address.get("1.0", tk.END).strip()
    city = entry_city.get()
    state = entry_state.get()
    pincode = entry_pincode.get()

    if not (name and address and city and state and pincode):
        messagebox.showwarning("Incomplete Form", "Please fill in all the fields.")
        return

    info = f"Name: {name}\nAddress: {address}\nCity: {city}\nState: {state}\nPincode: {pincode}"
    messagebox.showinfo("Submitted Information", info)

def clear_form():
    entry_name.delete(0, tk.END)
    text_address.delete("1.0", tk.END)
    entry_city.delete(0, tk.END)
    entry_state.delete(0, tk.END)
    entry_pincode.delete(0, tk.END)

# Create main window
root = tk.Tk()
root.title("Address Entry Form")
root.geometry("350x400")
root.config(bg="#f5f5f5")

# Title Label
label_title = tk.Label(root, text="Address Entry Form", font=("Arial", 14, "bold"), bg="#f5f5f5")
label_title.pack(pady=10)

# Frame for form fields
frame = tk.Frame(root, bg="#f5f5f5")
frame.pack(pady=5)

# Name
tk.Label(frame, text="Name:", font=("Arial", 11), bg="#f5f5f5").grid(row=0, column=0, sticky="w", padx=10, pady=5)
entry_name = tk.Entry(frame, width=25, font=("Arial", 11))
entry_name.grid(row=0, column=1, pady=5)

# Address
tk.Label(frame, text="Address:", font=("Arial", 11), bg="#f5f5f5").grid(row=1, column=0, sticky="nw", padx=10, pady=5)
text_address = tk.Text(frame, width=23, height=4, font=("Arial", 11))
text_address.grid(row=1, column=1, pady=5)

# City
tk.Label(frame, text="City:", font=("Arial", 11), bg="#f5f5f5").grid(row=2, column=0, sticky="w", padx=10, pady=5)
entry_city = tk.Entry(frame, width=25, font=("Arial", 11))
entry_city.grid(row=2, column=1, pady=5)

# State
tk.Label(frame, text="State:", font=("Arial", 11), bg="#f5f5f5").grid(row=3, column=0, sticky="w", padx=10, pady=5)
entry_state = tk.Entry(frame, width=25, font=("Arial", 11))
entry_state.grid(row=3, column=1, pady=5)

# Pincode
tk.Label(frame, text="Pincode:", font=("Arial", 11), bg="#f5f5f5").grid(row=4, column=0, sticky="w", padx=10, pady=5)
entry_pincode = tk.Entry(frame, width=25, font=("Arial", 11))
entry_pincode.grid(row=4, column=1, pady=5)

# Buttons
frame_buttons = tk.Frame(root, bg="#f5f5f5")
frame_buttons.pack(pady=10)

btn_submit = tk.Button(frame_buttons, text="Submit", command=submit_form, bg="#4CAF50", fg="white", font=("Arial", 11, "bold"))
btn_submit.grid(row=0, column=0, padx=10)

btn_clear = tk.Button(frame_buttons, text="Clear", command=clear_form, bg="#f44336", fg="white", font=("Arial", 11, "bold"))
btn_clear.grid(row=0, column=1, padx=10)

# Run main loop
root.mainloop()

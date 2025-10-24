import tkinter as tk
from tkinter import messagebox

def convert():
    try:
        inch = float(entry_inch.get())
        cm = inch * 2.54
        label_result.config(text=f"{inch} inch = {cm:.2f} cm")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number.")

# Create main window
root = tk.Tk()
root.title("Inch to Centimeter Converter")
root.geometry("300x200")
root.config(bg="#f2f2f2")

# Heading
label_title = tk.Label(root, text="Inch → Centimeter Converter", font=("Arial", 14, "bold"), bg="#f2f2f2")
label_title.pack(pady=10)

# Input label and entry box
frame_input = tk.Frame(root, bg="#f2f2f2")
frame_input.pack(pady=5)

label_inch = tk.Label(frame_input, text="Enter value in inches:", font=("Arial", 11), bg="#f2f2f2")
label_inch.grid(row=0, column=0, padx=5, pady=5)

entry_inch = tk.Entry(frame_input, width=10, font=("Arial", 11))
entry_inch.grid(row=0, column=1, padx=5, pady=5)

# Convert button
btn_convert = tk.Button(root, text="Convert", command=convert, bg="#4CAF50", fg="white", font=("Arial", 11, "bold"))
btn_convert.pack(pady=10)

# Result label
label_result = tk.Label(root, text="", font=("Arial", 12), bg="#f2f2f2", fg="blue")
label_result.pack(pady=5)

# Run the main event loop
root.mainloop()

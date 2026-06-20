import tkinter as tk
import random
import string

def generate_password():
    try:
        length = int(entry.get())

        if length < 4 or length > 20:
            result_var.set("Enter length between 4 and 20")
            return

        characters = string.ascii_letters + string.digits + string.punctuation

        password = ''.join(random.choice(characters) for _ in range(length))

        result_var.set(password)

        if length < 8:
            strength_label.config(text="Strength: Weak")
        elif length < 12:
            strength_label.config(text="Strength: Medium")
        else:
            strength_label.config(text="Strength: Strong")

    except ValueError:
        result_var.set("Enter a valid number")


root = tk.Tk()
root.title("Password Generator")
root.geometry("350x250")

tk.Label(root, text="Password Generator",
         font=("Arial", 16, "bold")).pack(pady=10)

tk.Label(root, text="Enter Password Length").pack()

entry = tk.Entry(root)
entry.pack(pady=5)

tk.Button(root, text="Generate Password",
          command=generate_password).pack(pady=10)

result_var = tk.StringVar()

tk.Entry(root, textvariable=result_var,
         width=35, justify="center").pack(pady=10)

strength_label = tk.Label(root, text="Strength: ")
strength_label.pack()

root.mainloop()
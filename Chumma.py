import tkinter as tk

def on_click():
    label.config(text="Hello, World!")

root = tk.Tk()
root.title("Basic App")

label = tk.Label(root, text="Welcome!")
label.pack(pady=10)

button = tk.Button(root, text="Click Me", command=on_click)
button.pack(pady=10)

root.mainloop()
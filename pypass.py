import random
import tkinter as tk
from tkinter import ttk

Chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!§$%&/()=?*+#"

root = tk.Tk()

root.title("PyPass")
root.geometry("200x300")

title = tk.Label(root, text="PyPass", font="Helvetica 18 bold")
title.pack(pady=(0, 20))


def PassLengthInputCLick(event):
    if PassLengthInput.get() == PassLengthInputPlaceholder:
        PassLengthInput.delete(0, tk.END)
        PassLengthInput.config(foreground="black")


PassLengthInputPlaceholder = "Password length"
PassLengthInput = ttk.Entry(root, foreground="grey")
PassLengthInput.insert(0, PassLengthInputPlaceholder)
PassLengthInput.pack()

PassLengthInput.bind("<FocusIn>", PassLengthInputCLick)

Password = ""


def GeneratePassword():
    global Password
    PassLength = int(PassLengthInput.get())
    for _ in range(PassLength):
        Password += random.choice(Chars)
    PasswordLabel.config(text=Password)


GenerateButton = tk.Button(root, text="generate", command=GeneratePassword)
GenerateButton.pack()

Label = tk.Label(text="Your new Password is:")
Label.pack(pady=(20, 0))
PasswordLabel = tk.Label(text="")
PasswordLabel.pack()


def PasswordCopy():
    root.clipboard_clear()
    root.clipboard_append(Password)


ClipboadButton = tk.Button(text="Copy", command=PasswordCopy)
ClipboadButton.pack()

root.mainloop()

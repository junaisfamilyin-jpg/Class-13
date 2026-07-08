from tkinter import *
import tkinter as tk


def func_name():
    print("Demo button clicked")


window = Tk()

window.title("Sample window")
window.geometry("400x500")

Label(text='Sample text ', fg='white', bg='green', height=2, width=20).pack()

Button(text='Click here', fg='white', bg='orange', height=2, width=10).pack()

Button(text='Demo', fg='white', bg='black', command=func_name).pack()

Entry(fg="black", bg="grey", width=50).pack()

Text(fg="black", bg="grey", height=10, width=40).pack()

window.mainloop()

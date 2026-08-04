# -*- coding: utf-8 -*-
"""
Created on Tue Aug  4 20:31:47 2026

@author: DIGI GHaDIR
"""

import tkinter as tk
from tkinter import messagebox

root = tk.Tk()

FONT_NORMAL = ("Arial", 12)
FONT_BUTTON = ("Arial", 10, "bold")

root.title("To-Do List")
root.geometry("500x500")
root.resizable(False, False)
root.config(bg="#F0F4F8")


header = tk.Frame(root, bg="#F0F4F8")
header.pack(pady=20)



main = tk.Frame(root, bg="#F0F4F8")
main.pack()


footer = tk.Frame(root, bg="#F0F4F8")
footer.pack(pady=20)


header_label = tk.Label(
    header,
    text="New Task",
    font=FONT_NORMAL,
    bg="#F0F4F8"
)
header.grid_columnconfigure(1, pad=10)
header_label.grid(row=0, column=0)

header_entry = tk.Entry(
    header,
    font=FONT_NORMAL,
    width=28
)
header_entry.grid(row=0, column=1)

header_button = tk.Button(
    header,
    text="Add",
    font=FONT_BUTTON,
    bg="#4A90E2",
    fg="white",
    width=8
)
header_button.grid(row=0, column=2, padx=10)

listbox = tk.Listbox(
    main,
    width=45,
    height=12,
    font=("Arial", 12),
    bg="white",
    selectbackground="#4A90E2"
)
listbox.pack()

footer_delete = tk.Button(
    footer,
    text="Delete",
    font=FONT_BUTTON,
    bg="#F39C12",
    fg="white",
    width=15
)
footer_delete.grid(row=0, column=0, padx=10)

footer_deleteall = tk.Button(
    footer,
    text="Delete All",
    font=FONT_BUTTON,
    bg="#E74C3C",
    fg="white",
    width=15
)
footer_deleteall.grid(row=0, column=1, padx=10)


def add():
    text = header_entry.get()

    if text == "":
        messagebox.showwarning("Warning", "Please enter a task")
        return

    listbox.insert(tk.END, text)
    header_entry.delete(0, tk.END)


def delete():
    try:
        index = listbox.curselection()[0]
        listbox.delete(index)
    except:
        messagebox.showwarning("Warning", "Select a task")


def deleteall():
    sure = messagebox.askyesno("Delete All", "Are you sure?")
    if sure:
        listbox.delete(0, tk.END)


header_button.config(command=add)
footer_delete.config(command=delete)
footer_deleteall.config(command=deleteall)

root.mainloop()

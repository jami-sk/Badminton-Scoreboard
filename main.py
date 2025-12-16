from src import *
import tkinter as tk
from tkinter import messagebox
import os

def on_closing():
    if messagebox.askokcancel("Quit", "Do you want to quit?"):
        root.destroy()
        os._exit(0)

root = tk.Tk()
root.title("SriRam Colony Badminton Tournament: 2025")
root.geometry("900x600")
root.minsize(400, 300)

# PanedWindow splits the window vertically into two sections (left / right)
paned = tk.PanedWindow(root, orient=tk.HORIZONTAL)
paned.pack(fill=tk.BOTH, expand=1)

left_frame = tk.Frame(paned, bg="white")
right_frame = tk.Frame(paned, bg="white")
paned.add(left_frame)
paned.add(right_frame)

root.protocol("WM_DELETE_WINDOW", on_closing)

if __name__ == "__main__":
    root.mainloop()
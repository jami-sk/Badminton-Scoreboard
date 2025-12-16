"""
Tkinter recreation of the "Sri Ram Colony Badminton Tournament - 2025" UI.

This script uses the uploaded image located at:
    /mnt/data/2eb3bef5-87de-4f76-9642-3ca7812e598c.png

It builds a header, a top row with a small image (as the coin/logo), Team/Court label,
match title, Set Score and Game Score boxes, and a 2x2 scoreboard area with a shuttlecock
thumbnail placed at the bottom-left panel.

Requires: Pillow (for image resizing). Install with: pip install pillow
"""

import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk

IMG_PATH = "/Users/santoshkumarjami/Documents/Badminton/static_images/shuttle_logo.jpeg"

# --------- Configuration ----------
HEADER_BG = "#e6f3e6"     # pale green header background
PANEL_BG = "#bfead1"      # pale green for top panels
TOP_FONT_COLOR = "#1f5b66"  # teal-ish for header text
SCORE_BG = "#23566f"      # deep blue for big score panels
SCORE_FG = "white"
PANEL_BORDER = "#164048"
PAD = 6
WIDTH = 1000
HEIGHT = 700
# ---------------------------------

def make_rounded_frame(parent, bg, bd=2):
    # Normal Frame with border color (we'll emulate rounded look with padding)
    frame = tk.Frame(parent, bg=bg, highlightthickness=bd, highlightbackground=PANEL_BORDER)
    return frame

root = tk.Tk()
root.title("Sri Ram Colony Badminton Tournament - 2025")
root.geometry(f"{WIDTH}x{HEIGHT}")
root.configure(bg=PANEL_BORDER)

# Load and prepare images (use same image scaled for logo and shuttlecock thumbnail)
def load_scaled_image(path, size):
    try:
        img = Image.open(path).convert("RGBA")
        img.thumbnail(size, Image.LANCZOS)
        return ImageTk.PhotoImage(img)
    except Exception as e:
        print("Image load error:", e)
        return None

logo_img = load_scaled_image(IMG_PATH, (70, 70))     # coin/logo approx
shuttle_img = load_scaled_image(IMG_PATH, (90, 90))  # shuttlecock thumbnail approx

# Header
header_frame = tk.Frame(root, bg=HEADER_BG, bd=0, highlightthickness=3, highlightbackground=PANEL_BORDER)
header_frame.pack(side="top", fill="x", padx=PAD, pady=PAD)

header_label = tk.Label(header_frame,
                        text="Sri Ram Colony Badminton Tournament - 2025",
                        bg=HEADER_BG, fg=TOP_FONT_COLOR,
                        font=("Helvetica", 26, "bold"))
header_label.pack(padx=14, pady=14)

# Top info row
top_row = tk.Frame(root, bg=PANEL_BORDER)
top_row.pack(side="top", fill="x", padx=PAD, pady=(0, PAD))

# left small logo + Team1 Court
left_block = make_rounded_frame(top_row, PANEL_BG)
left_block.pack(side="left", padx=(PAD, 4), pady=0)

# inside left block: a small image and "Team1 Court" label
left_inner = tk.Frame(left_block, bg=PANEL_BG)
left_inner.pack(padx=8, pady=8)
if logo_img:
    lbl_logo = tk.Label(left_inner, image=logo_img, bg=PANEL_BG)
    lbl_logo.grid(row=0, column=0, rowspan=2, sticky="w", padx=(0,8))
lbl_teamcourt = tk.Label(left_inner, text="Team1\nCourt", bg=PANEL_BG, fg=TOP_FONT_COLOR,
                         font=("Helvetica", 14, "bold"), justify="left")
lbl_teamcourt.grid(row=0, column=1, sticky="w")

# center big title
title_block = make_rounded_frame(top_row, PANEL_BG)
title_block.pack(side="left", fill="x", expand=True, padx=4, pady=0)

title_label = tk.Label(title_block, text="Team1 Vs Team2", bg=PANEL_BG, fg=TOP_FONT_COLOR,
                       font=("Helvetica", 28, "bold"))
title_label.pack(padx=8, pady=8)

# Set Score box
setscore_block = make_rounded_frame(top_row, PANEL_BG)
setscore_block.pack(side="left", padx=4, pady=0)

setscore_lbl = tk.Label(setscore_block, text="Set Score", bg=PANEL_BG, fg=TOP_FONT_COLOR,
                        font=("Helvetica", 16, "bold"))
setscore_lbl.pack(padx=18, pady=16)

# Game Score box
gamescore_block = make_rounded_frame(top_row, PANEL_BG)
gamescore_block.pack(side="left", padx=(4, PAD), pady=0)

gamescore_lbl = tk.Label(gamescore_block, text="Game Score", bg=PANEL_BG, fg=TOP_FONT_COLOR,
                         font=("Helvetica", 16, "bold"))
gamescore_lbl.pack(padx=18, pady=16)

# Main scoreboard area (2 rows x 2 columns)
board_frame = tk.Frame(root, bg=PANEL_BORDER)
board_frame.pack(side="top", fill="both", expand=True, padx=PAD, pady=(0, PAD))

# Configure grid so rows/cols expand
board_frame.rowconfigure(0, weight=1)
board_frame.rowconfigure(1, weight=1)
board_frame.columnconfigure(0, weight=1)
board_frame.columnconfigure(1, weight=1)

# Utility to create a score cell
def create_score_cell(parent, text, row, col, include_image=False, image_obj=None):
    cell = tk.Frame(parent, bg=SCORE_BG, highlightthickness=2, highlightbackground=PANEL_BORDER)
    cell.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)
    # center content
    inner = tk.Frame(cell, bg=SCORE_BG)
    inner.place(relx=0.5, rely=0.5, anchor="center")
    lbl = tk.Label(inner, text=text, bg=SCORE_BG, fg=SCORE_FG, font=("Helvetica", 24, "bold"))
    lbl.pack()
    if include_image and image_obj:
        # place a small image under/next to text
        img_label = tk.Label(inner, image=image_obj, bg=SCORE_BG)
        img_label.pack(pady=(8,0))
    return cell

# Top-left: Team1 - 2
create_score_cell(board_frame, "Team1 - 2", 0, 0)

# Top-right: Team2 - 1
create_score_cell(board_frame, "Team2 - 1", 0, 1)

# Bottom-left: Team1 - 1 (with shuttlecock thumbnail)
create_score_cell(board_frame, "Team1 - 1", 1, 0, include_image=True, image_obj=shuttle_img)

# Bottom-right: Team2 - 2
create_score_cell(board_frame, "Team2 - 2", 1, 1)

# Make the UI responsive on resize
def on_resize(event):
    # optional: could implement dynamic font scaling if desired
    pass

root.bind("<Configure>", on_resize)

# Run
root.mainloop()

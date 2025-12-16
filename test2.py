import tkinter as tk
from tkinter import font
from PIL import Image, ImageTk

SHUTTLE_PATH = "/Users/santoshkumarjami/Documents/Badminton/static_images/shuttle_logo.jpeg"
COIN_PATH = "/Users/santoshkumarjami/Documents/Badminton/static_images/coin_logo.jpeg"
PLAYER_PATH = "/Users/santoshkumarjami/Documents/Badminton/static_images/player.png"

# Colors
HEADER_BG = "#e6f6e8"       # pale header
PANEL_BG = "#dff0df"        # pale panel
TEXT_TEAL = "#235e6b"       # teal text
SCORE_BG = "#23566f"        # deep blue score panels
SCORE_FG = "white"
BORDER = "#0f3b40"

# Geometry
WIN_W, WIN_H = 1200, 820
PAD = 8

def load_image(path, size):
    try:
        im = Image.open(path).convert("RGBA")
        im.thumbnail(size, Image.LANCZOS)
        return ImageTk.PhotoImage(im)
    except Exception as e:
        print("Image load error:", e)
        return None

class ScoreboardApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sri Ram Colony Badminton Tournament - 2025")
        self.geometry(f"{WIN_W}x{WIN_H}")
        self.configure(bg=BORDER)

        # load images
        self.shuttle_img = load_image(SHUTTLE_PATH, (100, 100))
        self.coin_img = load_image(COIN_PATH, (50, 50))
        self.player_img = load_image(PLAYER_PATH, (90, 90))

        self._build_ui()

    def _rounded_frame(self, parent, bg=PANEL_BG, bd=2):
        frame = tk.Frame(parent, bg=bg, highlightthickness=bd, highlightbackground=BORDER)
        return frame

    def _build_ui(self):
        # Header
        header = tk.Frame(self, bg=HEADER_BG, highlightthickness=3, highlightbackground=BORDER)
        header.pack(side="top", fill="x", padx=PAD, pady=PAD)
        header_lbl = tk.Label(header, text="Sri Ram Colony Badminton Tournament - 2025",
                              bg=HEADER_BG, fg=TEXT_TEAL,
                              font=("Helvetica", 36, "bold"))
        header_lbl.pack(padx=20, pady=18)

        # Top info row
        top_row = tk.Frame(self, bg=BORDER)
        top_row.pack(side="top", fill="x", padx=PAD, pady=(0, PAD))

        # Left block (logo + Team1 Court)
        left_block = self._rounded_frame(top_row)
        left_block.pack(side="left", padx=(PAD,4), pady=0)
        li = tk.Frame(left_block, bg=PANEL_BG)
        li.pack(padx=8, pady=8)
        if self.coin_img:
            L = tk.Label(li, image=self.coin_img, bg=PANEL_BG)
            L.grid(row=0, column=0, rowspan=2, sticky="w", padx=(0,8))
        tk.Label(li, text="Team1\nCourt", bg=PANEL_BG, fg=TEXT_TEAL,
                 font=("Helvetica", 16, "bold"), justify="left").grid(row=0, column=1, sticky="w")

        # Center big title
        title_block = self._rounded_frame(top_row)
        title_block.pack(side="left", fill="x", expand=True, padx=4, pady=0)
        tk.Label(title_block, text="Team1 Vs Team2", bg=PANEL_BG, fg=TEXT_TEAL,
                 font=("Helvetica", 34, "bold")).pack(padx=8, pady=12)

        # Set Score and Game Score blocks
        set_block = self._rounded_frame(top_row)
        set_block.pack(side="left", padx=4, pady=0)
        tk.Label(set_block, text="Set Score", bg=PANEL_BG, fg=TEXT_TEAL,
                 font=("Helvetica", 18, "bold")).pack(padx=18, pady=16)

        game_block = self._rounded_frame(top_row)
        game_block.pack(side="left", padx=(4,PAD), pady=0)
        tk.Label(game_block, text="Game Score", bg=PANEL_BG, fg=TEXT_TEAL,
                 font=("Helvetica", 18, "bold")).pack(padx=18, pady=16)

        # Main board area
        board = tk.Frame(self, bg=BORDER)
        board.pack(side="top", fill="both", expand=True, padx=PAD, pady=PAD)

        # configure grid: 2 rows (top/bottom), 5 columns (left bar, left big, center column, right big, right bar)
        for r in (0,1):
            board.rowconfigure(r, weight=1, uniform="rows")
        # column weights (narrow, large, medium, large, narrow)
        board.columnconfigure(0, weight=1, uniform="cols")
        board.columnconfigure(1, weight=6, uniform="cols")
        board.columnconfigure(2, weight=2, uniform="cols")
        board.columnconfigure(3, weight=6, uniform="cols")
        board.columnconfigure(4, weight=1, uniform="cols")

        # Narrow left bar with plus
        left_bar = tk.Frame(board, bg=SCORE_BG, highlightthickness=3, highlightbackground=BORDER)
        left_bar.grid(row=0, column=0, rowspan=2, sticky="nsew", padx=2, pady=2)
        # plus sign centered
        plus_lbl = tk.Label(left_bar, text="+", bg=SCORE_BG, fg=SCORE_FG, font=("Helvetica", 40, "bold"))
        plus_lbl.place(relx=0.5, rely=0.5, anchor="center")

        # Narrow right bar with plus
        right_bar = tk.Frame(board, bg=SCORE_BG, highlightthickness=3, highlightbackground=BORDER)
        right_bar.grid(row=0, column=4, rowspan=2, sticky="nsew", padx=2, pady=2)
        plus_lbl_r = tk.Label(right_bar, text="+", bg=SCORE_BG, fg=SCORE_FG, font=("Helvetica", 40, "bold"))
        plus_lbl_r.place(relx=0.5, rely=0.5, anchor="center")

        # Large left top cell (Team 1 - top)
        left_top = tk.Frame(board, bg=SCORE_BG, highlightthickness=3, highlightbackground=BORDER)
        left_top.grid(row=0, column=1, sticky="nsew", padx=2, pady=2)
        tk.Label(left_top, text="Team 1 – 2\nName", bg=SCORE_BG, fg=SCORE_FG,
                 font=("Helvetica", 28, "bold")).place(relx=0.5, rely=0.45, anchor="center")

        # Large right top cell (Team 2 - top)
        right_top = tk.Frame(board, bg=SCORE_BG, highlightthickness=3, highlightbackground=BORDER)
        right_top.grid(row=0, column=3, sticky="nsew", padx=2, pady=2)
        tk.Label(right_top, text="Team 2 – 1\nName", bg=SCORE_BG, fg=SCORE_FG,
                 font=("Helvetica", 28, "bold")).place(relx=0.5, rely=0.45, anchor="center")

        # Large left bottom cell (Team 1 - bottom)
        left_bot = tk.Frame(board, bg=SCORE_BG, highlightthickness=3, highlightbackground=BORDER)
        left_bot.grid(row=1, column=1, sticky="nsew", padx=2, pady=2)
        tk.Label(left_bot, text="Team1 – 2\nName", bg=SCORE_BG, fg=SCORE_FG,
                 font=("Helvetica", 28, "bold")).place(relx=0.5, rely=0.45, anchor="center")

        # Large right bottom cell (Team 2 - bottom)
        right_bot = tk.Frame(board, bg=SCORE_BG, highlightthickness=3, highlightbackground=BORDER)
        right_bot.grid(row=1, column=3, sticky="nsew", padx=2, pady=2)
        tk.Label(right_bot, text="Team 2 – 2\nName", bg=SCORE_BG, fg=SCORE_FG,
                 font=("Helvetica", 28, "bold")).place(relx=0.5, rely=0.45, anchor="center")

        # Middle column (2x2 small top cells with image beneath them and 2x2 small bottom)
        center_col = tk.Frame(board, bg=BORDER)
        center_col.grid(row=0, column=2, rowspan=2, sticky="nsew", padx=2, pady=2)
        center_col.rowconfigure(0, weight=1)
        center_col.rowconfigure(1, weight=1)
        center_col.columnconfigure(0, weight=1)

        # top two small tiles (Pic 1-2 and Pic 2-1) stacked horizontally inside a mini-frame
        top_mini = tk.Frame(center_col, bg=BORDER)
        top_mini.grid(row=0, column=0, sticky="nsew")
        top_mini.columnconfigure(0, weight=1)
        top_mini.columnconfigure(1, weight=1)

        pic12 = tk.Frame(top_mini, bg=SCORE_BG, highlightthickness=2, highlightbackground=BORDER)
        pic12.grid(row=0, column=0, sticky="nsew", padx=2, pady=2)
        tk.Label(pic12, text="Pic 1-2", bg=SCORE_BG, fg=SCORE_FG, font=("Helvetica", 18, "bold")).place(relx=0.5, rely=0.35, anchor="center")

        pic21 = tk.Frame(top_mini, bg=SCORE_BG, highlightthickness=2, highlightbackground=BORDER)
        pic21.grid(row=0, column=1, sticky="nsew", padx=2, pady=2)
        tk.Label(pic21, text="Pic 2-1", bg=SCORE_BG, fg=SCORE_FG, font=("Helvetica", 18, "bold")).place(relx=0.5, rely=0.35, anchor="center")

        # below those small tiles, two thumbnails (top row of thumbnails)
        thumb_row_top = tk.Frame(center_col, bg=BORDER)
        thumb_row_top.grid(row=0, column=0, sticky="s", pady=(0, 0))
        # place thumbnails centered in the middle area under the two small tiles
        thumb_container_top = tk.Frame(center_col, bg=BORDER)
        thumb_container_top.grid(row=0, column=0, sticky="s", pady=(80,0))  # push downward to align like reference
        # create a two-image horizontal layout
        t_left = tk.Frame(thumb_container_top, bg=BORDER)
        t_left.pack(side="left", padx=8)
        if self.player_img:
            tk.Label(t_left, image=self.player_img, bg=BORDER).pack()
        t_right = tk.Frame(thumb_container_top, bg=BORDER)
        t_right.pack(side="left", padx=8)
        if self.player_img:
            tk.Label(t_right, image=self.player_img, bg=BORDER).pack()

        # bottom two small tiles (Pic 1-2 and Pic 2-2)
        bottom_mini = tk.Frame(center_col, bg=BORDER)
        bottom_mini.grid(row=1, column=0, sticky="nsew")
        bottom_mini.columnconfigure(0, weight=1)
        bottom_mini.columnconfigure(1, weight=1)

        pic12b = tk.Frame(bottom_mini, bg=SCORE_BG, highlightthickness=2, highlightbackground=BORDER)
        pic12b.grid(row=0, column=0, sticky="nsew", padx=2, pady=2)
        tk.Label(pic12b, text="Pic 1-2", bg=SCORE_BG, fg=SCORE_FG, font=("Helvetica", 18, "bold")).place(relx=0.5, rely=0.35, anchor="center")

        pic22 = tk.Frame(bottom_mini, bg=SCORE_BG, highlightthickness=2, highlightbackground=BORDER)
        pic22.grid(row=0, column=1, sticky="nsew", padx=2, pady=2)
        tk.Label(pic22, text="Pic 2-2", bg=SCORE_BG, fg=SCORE_FG, font=("Helvetica", 18, "bold")).place(relx=0.5, rely=0.35, anchor="center")

        # thumbnails beneath bottom small tiles (bottom row thumbnails)
        thumb_container_bot = tk.Frame(center_col, bg=BORDER)
        thumb_container_bot.grid(row=1, column=0, sticky="s", pady=(40,10))
        tb_left = tk.Frame(thumb_container_bot, bg=BORDER)
        tb_left.pack(side="left", padx=8)
        if self.player_img:
            tk.Label(tb_left, image=self.player_img, bg=BORDER).pack()
        tb_right = tk.Frame(thumb_container_bot, bg=BORDER)
        tb_right.pack(side="left", padx=8)
        if self.player_img:
            tk.Label(tb_right, image=self.player_img, bg=BORDER).pack()

        # draw grid lines between central mini cells to visually match the reference:
        # (we create thin frames between tiles already via padx/pady and highlightthickness)

        # responsiveness handled by grid weights - fonts are fixed but look good on resize

if __name__ == "__main__":
    app = ScoreboardApp()
    app.mainloop()

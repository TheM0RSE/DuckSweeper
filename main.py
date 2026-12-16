import sys
import os
import tkinter as tk
import random
from pygame import mixer
from PIL import Image, ImageTk
from enum import Enum

NUMBER_COLORS = {
    1: "yellow",
    2: "green",
    3: "blue",
    4: "purple",
    5: "red",
    6: "sky blue",
    7: "hot pink",
    8: "chartreuse3",
}

DIFFICULTIES = {
    "DUCK": {
        "GRID_SIZE": 9,
        "DUCK_AMOUNT": 10,
        "BACKGROUND": "yellow",
    },
    "DUCKIER": {
        "GRID_SIZE": 16,
        "DUCK_AMOUNT": 40,
        "BACKGROUND": "orange",
    },
    "DUCKIEST": {
        "GRID_SIZE": 25,
        "DUCK_AMOUNT": 125,
        "BACKGROUND": "red",
    },
}


def restart_program():
    python = sys.executable
    os.execl(python, python, *sys.argv)


class Tile:
    def __init__(
        self, x: int, y: int, duck=False, revealed=False, surrounds=0, flag=False
    ):
        self.x = x
        self.y = y
        self.duck = duck  # Is there a duck on this tile?
        self.revealed = revealed  # Is this tiled revealed?
        self.surrounds = surrounds  # How many ducks surrounds this tile?
        self.flag = flag


class DuckSweeper:
    def __init__(self, root):
        self.root = root
        self.root.title("DuckSweeper")
        self.root.geometry("800x800")
        self.root.minsize(200, 200)
        self.root.maxsize(800, 800)

        self.board: list[list]
        self.tiles: list[list]
        self.tiles_left: int
        self.grid_size: int
        self.duck_amount: int
        self.first_click = False

        self.duck_logo = self.getEmoji("duck", 50)
        self.duck_tile = self.getEmoji("duck", 20)
        self.flag_emoji = self.getEmoji("flag", 20)

        mixer.init()
        self.quack = mixer.Sound("Quack.mp3")

        self.title_label = tk.Label(
            self.root,
            image=self.duck_logo,
            text="Sweeper",
            compound="left",
            font=("Arial", 50),
            fg="black",
            justify="center",
        )
        self.title_label.pack(side="top", anchor="center", pady=20)
        # Create start frame:
        self.start_frame = tk.Frame(root)
        for difficulty in DIFFICULTIES:
            tk.Button(
                self.start_frame,
                text=difficulty,
                fg="black",
                bg=DIFFICULTIES[difficulty]["BACKGROUND"],
                font=("Arial", 40),
                command=lambda diff=difficulty: self.set_difficulty(diff),
            ).pack()
        self.start_frame.pack(expand=True)
        # Create game frame:
        self.game_frame = tk.Frame(root)
        self.tiles: dict
        # Create result screen:
        self.result_frame = tk.Frame(root)
        self.result_label = tk.Label(
            self.result_frame,
            image=self.duck_logo,
            text="RESULT",
            compound="right",
            font=("Arial", 60),
            fg="white",
        )
        self.result_label.pack(pady=40)
        tk.Button(
            self.result_frame,
            text="RESTART",
            font=("Arial", 60),
            fg="white",
            bg="red",
            command=restart_program,
        ).pack(pady=40)

    def create_game_frame(self):
        self.tiles = self.create_button_grid()
        for i in range(self.grid_size):
            self.game_frame.grid_rowconfigure(i, weight=1)
            self.game_frame.grid_columnconfigure(i, weight=1)
        self.game_frame.pack(expand=True)

    def create_button_grid(self):
        button_grid = []
        for row in range(self.grid_size):
            button_row = []
            for col in range(self.grid_size):
                button = tk.Button(
                    self.game_frame,
                    width=2,
                    height=2,
                    font=("Arial", 16),
                    command=lambda r=row, c=col: self.on_click(r, c),
                )
                button.bind(
                    "<Button-3>",
                    lambda event, r=row, c=col: self.on_right_click(event, r, c),
                )
                button.bind(
                    "<Button-2>",
                    lambda event, r=row, c=col: self.on_right_click(event, r, c),
                )  # MacOS being weird
                button.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)
                button_row.append(button)
            button_grid.append(button_row)
        return button_grid

    def on_click(self, row, col):
        if not self.first_click:
            self.first_click = True
            self.board = self.createBoard()
            self.placeDucks((row, col))
            self.setSurrounds()
        if self.board[row][col].flag:
            return
        self.revealTile(self.board[row][col])

    def on_right_click(self, _event, row, col):
        if not self.first_click:
            return
        tile = self.board[row][col]
        if tile.flag:
            tile.flag = False
            self.tiles[row][col].config(image="")
        else:
            tile.flag = True
            self.tiles[row][col].config(image=self.flag_emoji)

    def set_difficulty(self, difficulty):
        if difficulty in DIFFICULTIES:
            self.grid_size = DIFFICULTIES[difficulty]["GRID_SIZE"]
            self.duck_amount = DIFFICULTIES[difficulty]["DUCK_AMOUNT"]
            self.tiles_left = self.grid_size**2 - self.duck_amount
            self.start_frame.pack_forget()
            self.create_game_frame()

    def createBoard(self) -> list[list]:
        board_tiles = []
        for row in range(self.grid_size):
            tile_row = []
            for col in range(self.grid_size):
                tile_row.append(Tile(row, col))
            board_tiles.append(tile_row)
        return board_tiles

    def placeDucks(self, click_coord: tuple):
        count = 0
        while count < self.duck_amount:
            val = random.randint(0, self.grid_size * self.grid_size - 1)

            row = val // self.grid_size
            col = val % self.grid_size

            if not self.board[row][col].duck and click_coord != (row, col):
                count += 1
                self.board[row][col].duck = True

    def setSurrounds(self):
        for row in range(self.grid_size):
            for col in range(self.grid_size):
                if self.board[row][col].duck:  # If this tile is already a duck, skip it
                    continue
                surrounds = 0
                for r in self.board[max(0, row - 1) : min(self.grid_size, row + 2)]:
                    for tile in r[max(0, col - 1) : min(self.grid_size, col + 2)]:
                        if tile.duck:
                            surrounds += 1
                self.board[row][col].surrounds = surrounds

    def revealTile(self, tile: Tile):
        if tile.duck:
            self.quack.play()
            self.revealAllTiles()
            self.gameOver()
            return
        if tile.revealed:
            return
        tile.revealed = True
        self.tiles_left -= 1
        self.updateRevealedTile(tile)
        if self.tiles_left <= 0:
            self.youWin()
            return
        if tile.surrounds == 0:
            for r in self.board[max(0, tile.x - 1) : min(self.grid_size, tile.x + 2)]:
                for t in r[max(0, tile.y - 1) : min(self.grid_size, tile.y + 2)]:
                    if t.revealed:
                        continue
                    self.revealTile(t)

    def updateRevealedTile(self, tile: Tile):
        self.tiles[tile.x][tile.y]["state"] = "disabled"
        self.tiles[tile.x][tile.y].config(bg="gray")
        if tile.duck:
            self.tiles[tile.x][tile.y].config(
                image=self.duck_tile,
            )
        elif tile.surrounds != 0:
            self.tiles[tile.x][tile.y].config(
                text=tile.surrounds,
                disabledforeground=NUMBER_COLORS[tile.surrounds],
            )

    def revealAllTiles(self):
        for row in self.board:
            for tile in row:
                if not tile.revealed:
                    self.updateRevealedTile(tile)

    def gameOver(self):
        self.game_frame.pack_forget()
        self.result_label.config(text="YOU GOT", image=self.duck_logo)
        self.result_frame.pack(expand=True)

    def youWin(self):
        self.game_frame.pack_forget()
        self.result_label.config(text="YOU CLEARED THE ", image=self.duck_logo)
        self.result_frame.pack(expand=True)

    def getEmoji(self, emoji, size=20):
        if emoji == "duck":
            image = Image.open(r"1f986.png")
            image = image.resize((size, size), Image.Resampling.LANCZOS)
            return ImageTk.PhotoImage(image)
        if emoji == "flag":
            image = Image.open(r"1f6a9.png")
            image = image.resize((size, size), Image.Resampling.LANCZOS)
            return ImageTk.PhotoImage(image)
        return


if __name__ == "__main__":
    root = tk.Tk()
    game = DuckSweeper(root)
    root.mainloop()

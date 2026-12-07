import sys
import os
import tkinter as tk
from tkinter import font
import random
from pygame import mixer

GRID_SIZE = 9
DUCK_AMOUNT = 10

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

board: list[list]
tiles: list[list]
first_click = False

mixer.init()
quack = mixer.Sound("Quack.mp3")


def main():
    createTk()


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


def on_click(row, col):
    global first_click
    global board
    if not first_click:
        first_click = True
        board = createBoard()
        placeDucks((row, col))
        setSurrounds()
    revealTile(board[row][col])


def on_right_click(_event, row, col):
    if not first_click:
        return
    tile = board[row][col]
    if tile.flag:
        tile.flag = False
        tiles[row][col].config(text="")
    else:
        tile.flag = True
        tiles[row][col].config(text="🚩")


def createBoard() -> list[list]:
    board_tiles = []
    for row in range(GRID_SIZE):
        tile_row = []
        for col in range(GRID_SIZE):
            tile_row.append(Tile(row, col))
        board_tiles.append(tile_row)
    return board_tiles


def placeDucks(click_coord: tuple):
    count = 0
    while count < DUCK_AMOUNT:
        val = random.randint(0, GRID_SIZE * GRID_SIZE - 1)

        row = val // GRID_SIZE
        col = val % GRID_SIZE

        if not board[row][col].duck and click_coord != (row, col):
            count += 1
            board[row][col].duck = True
    return board


def setSurrounds():
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            if board[row][col].duck:  # If this tile is already a bomb, skip it
                continue
            surrounds = 0
            for r in board[max(0, row - 1) : min(GRID_SIZE, row + 2)]:
                for tile in r[max(0, col - 1) : min(GRID_SIZE, col + 2)]:
                    if tile.duck:
                        surrounds += 1
            board[row][col].surrounds = surrounds


def revealTile(tile: Tile):
    if tile.duck:
        tiles[tile.x][tile.y].config(
            text="🦆",
        )
        quack.play()
    if tile.revealed:
        return
    tile.revealed = True
    tiles[tile.x][tile.y]["state"] = "disabled"
    tiles[tile.x][tile.y].config(bg="gray")
    if tile.surrounds == 0:
        for r in board[max(0, tile.x - 1) : min(GRID_SIZE, tile.x + 2)]:
            for t in r[max(0, tile.y - 1) : min(GRID_SIZE, tile.y + 2)]:
                if t.revealed:
                    continue
                revealTile(t)
    else:
        tiles[tile.x][tile.y].config(
            text=tile.surrounds,
            disabledforeground=NUMBER_COLORS[tile.surrounds],
        )


def restart_program():
    python = sys.executable
    os.execl(python, python, *sys.argv)


def createTk():
    global tiles
    root = tk.Tk()
    root.title("🦆Sweeper")
    root.geometry("800x800")
    root.minsize(200, 200)
    root.maxsize(1000, 1000)

    # KILLSCREEN
    kill_screen = tk.Frame(root, bg="#333")
    tk.Label(
        kill_screen,
        text="YOU GOT 🦆-ed",
        font=("JetBrainsMono Nerd Font", 20),
        fg="white",
    ).pack(pady=40)
    tk.Button(
        kill_screen,
        text="RESTART",
        font=("JetBrainsMono Nerd Font", 20),
        fg="white",
        bg="red",
        command=restart_program,
    )

    grid_frame = tk.Frame(root)

    grid_frame.pack(expand=True)

    tk.Label(
        root,
        text="🦆Sweeper",
        font=("JetBrainsMono Nerd Font", 50),
        fg="black",
        justify="center",
    ).pack(side="top", anchor="center", pady=20)

    tiles = []

    for row in range(GRID_SIZE):
        button_row = []
        for col in range(GRID_SIZE):
            button = tk.Button(
                grid_frame,
                width=2,
                height=2,
                font=("Arial", 16),
                command=lambda r=row, c=col: on_click(r, c),
            )
            button.bind(
                "<Button-3>", lambda event, r=row, c=col: on_right_click(event, r, c)
            )
            button.bind(
                "<Button-2>", lambda event, r=row, c=col: on_right_click(event, r, c)
            )  # MacOS being weird

            button.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)
            button_row.append(button)
        tiles.append(button_row)

    root.mainloop()


if __name__ == "__main__":
    main()

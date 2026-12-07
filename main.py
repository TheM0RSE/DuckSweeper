import tkinter as tk
import random

GRID_SIZE = 9
DUCK_AMOUNT = 10

board: list[list]
tiles: list[list]
first_click: tuple = ()


def main():
    createTk()


class Tile:
    def __init__(self, x: int, y: int, duck=False, revealed=False, surrounds=0):
        self.x = x
        self.y = y
        self.duck = duck  # Is there a duck on this tile?
        self.revealed = revealed  # Is this tiled revealed?
        self.surrounds = surrounds  # How many ducks surrounds this tile?


def on_click(row, col):
    global first_click
    global board
    if not first_click:
        first_click = (row, col)
        print(first_click)
        board = createBoard()
        placeDucks()
        setSurrounds()
    revealTile(board[row][col])


def createBoard() -> list[list]:
    board_tiles = []
    for row in range(GRID_SIZE):
        tile_row = []
        for col in range(GRID_SIZE):
            tile_row.append(Tile(row, col))
        board_tiles.append(tile_row)
    return board_tiles


def placeDucks():
    count = 0
    while count < DUCK_AMOUNT:
        val = random.randint(0, GRID_SIZE * GRID_SIZE - 1)

        row = val // GRID_SIZE
        col = val % GRID_SIZE

        if not board[row][col].duck and first_click != (row, col):
            count += 1
            board[row][col].duck = True
    return board


def setSurrounds():
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            if board[row][col].duck:  # If this tile is already a bomb, skip it
                continue
            surrounding = 0
            for r in board[max(0, row - 1) : min(GRID_SIZE, row + 2)]:
                for tile in r[max(0, col - 1) : min(GRID_SIZE, col + 2)]:
                    if tile.duck:
                        surrounding += 1
            board[row][col].surrounding = surrounding


def showAllValues():
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            if board[row][col].duck:
                tiles[row][col].config(text="DUCK")
            else:
                tiles[row][col].config(text=board[row][col].surrounding)


def revealTile(tile: Tile):
    if tile.duck:
        print("DEAD")
        return
    if tile.revealed:
        return
    tiles[tile.x][tile.y].config(text=tile.surrounding)
    tiles[tile.x][tile.y]["state"] = "disabled"
    if tile.surrounding == 0:
        for r in board[max(0, tile.x - 1) : min(GRID_SIZE, tile.x + 2)]:
            for t in r[max(0, tile.y - 1) : min(GRID_SIZE, tile.y + 2)]:
                if t.revealed:
                    continue
                revealTile(t)


def createTk():
    global tiles
    root = tk.Tk()

    root.title("DuckSweeper")

    tiles = []

    for row in range(GRID_SIZE):
        button_row = []
        for col in range(GRID_SIZE):
            button = tk.Button(
                root, width=2, height=2, command=lambda r=row, c=col: on_click(r, c)
            )
            button.grid(row=row, column=col)
            button_row.append(button)
        tiles.append(button_row)
    root.minsize(200, 200)
    root.maxsize(500, 500)
    root.geometry("500x500")
    root.mainloop()


if __name__ == "__main__":
    main()

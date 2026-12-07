import tkinter as tk
import random

GRID_SIZE = 9
DUCK_AMOUNT = 10

board: list[list]
buttons: list[list]


def main():
    global board
    board = createBoard()
    placeDucks(board)
    setSurrounds(board)
    createTk()


class Tile:
    def __init__(self, duck=False, revealed=False, surrounds=0):
        self.duck = duck  # Is there a duck on this tile?
        self.revealed = revealed  # Is this tiled revealed?
        self.surrounds = surrounds  # How many ducks surrounds this tile?


def on_click(row, col):
    print(f"Clicked: {row}, {col}\n")


def createBoard() -> list[list]:
    board_tiles = []
    for row in range(GRID_SIZE):
        tile_row = []
        for col in range(GRID_SIZE):
            tile_row.append(Tile())
        board_tiles.append(tile_row)
    return board_tiles


def placeDucks(board: list[list]):
    count = 0
    while count < DUCK_AMOUNT:
        val = random.randint(0, GRID_SIZE * GRID_SIZE - 1)

        row = val // GRID_SIZE
        col = val % GRID_SIZE

        if not board[row][col].duck:
            count += 1
            board[row][col].duck = True
    return board


def setSurrounds(board: list[list]):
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


def showAllValues(board: list[list]):
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            if board[row][col].duck:
                buttons[row][col].config(text="DUCK")
            else:
                buttons[row][col].config(text=board[row][col].surrounding)


def createTk():
    global buttons
    root = tk.Tk()

    root.title("DuckSweeper")

    buttons = []

    for row in range(GRID_SIZE):
        button_row = []
        for col in range(GRID_SIZE):
            button = tk.Button(
                root, width=2, height=2, command=lambda r=row, c=col: on_click(r, c)
            )
            button.grid(row=row, column=col)
            button_row.append(button)
        buttons.append(button_row)
    root.minsize(200, 200)
    root.maxsize(500, 500)
    root.geometry("500x500")
    showAllValues(board)
    root.mainloop()


if __name__ == "__main__":
    main()

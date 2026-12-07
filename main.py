import tkinter as tk

width = 10
height = 6


def on_click(row, col):
    print(f"Clicked: {row}, {col}\n")


def createTk():
    root = tk.Tk()

    root.title("DuckSweeper")

    buttons = []

    for row in range(height):
        button_row = []
        for col in range(width):
            button = tk.Button(
                root, width=2, height=2, command=lambda r=row, c=col: on_click(r, c)
            )

            button.grid(row=row, column=col)
            button_row.append(button)
        buttons.append(button_row)
    root.minsize(200, 200)
    root.maxsize(500, 500)
    root.geometry("500x500")
    root.mainloop()


def main():
    createTk()


if __name__ == "__main__":
    main()

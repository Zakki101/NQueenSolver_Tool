import tkinter as tk
from tkinter import messagebox
from queen_solver import QueenSolver

class Board:
    def __init__(self, root, n):
        self.n = n
        self.root = root
        self.board_window = tk.Toplevel(root)
        self.board_window.title("Enter Board Configuration")

        self.board_buttons = []
        self.board_colors = [["#FFFFFF"] * n for _ in range(n)]
        self.selected_color = None  # Warna yang dipilih

        self.create_color_buttons()
        self.create_board_buttons()
        self.create_control_buttons()

    def create_color_buttons(self):
        color_frame = tk.Frame(self.board_window)
        color_frame.grid(row=self.n, columnspan=self.n)

        for i in range(1, self.n + 1):
            color = "#{:02x}{:02x}{:02x}".format((i * 70) % 256, (i * 120) % 256, (i * 170) % 256)
            color_button = tk.Button(color_frame, bg=color, width=4, height=2,
                                    command=lambda c=color: self.select_color(c))
            color_button.grid(row=0, column=i - 1)
            color_button.config(highlightthickness=0)

    def create_board_buttons(self):
        for i in range(self.n):
            row_buttons = []
            for j in range(self.n):
                button = tk.Button(self.board_window, bg="#FFFFFF", width=4, height=2,
                                   command=lambda i=i, j=j: self.colorize_square(i, j))
                button.grid(row=i, column=j, padx=1, pady=1)
                row_buttons.append(button)
            self.board_buttons.append(row_buttons)

    def create_control_buttons(self):
        tk.Button(self.board_window, text="Submit", command=self.submit_board).grid(row=self.n + 1, columnspan=self.n)
        tk.Button(self.board_window, text="Clear Queens", command=self.clear_queens).grid(row=self.n + 2, columnspan=self.n)

    def select_color(self, color):
        self.selected_color = color  # Set warna yang dipilih

    def colorize_square(self, row, col):
        if self.selected_color:  # Jika warna dipilih, terapkan ke sel
            self.board_buttons[row][col].config(bg=self.selected_color)
            self.board_colors[row][col] = self.selected_color

    def clear_queens(self):
        for i in range(self.n):
            for j in range(self.n):
                if self.board_buttons[i][j].cget('text') == 'Q':
                    self.board_buttons[i][j].config(text='')

    def submit_board(self):
        board = []
        color_to_zone = {}
        zone_counter = 1

        for i in range(self.n):
            row = []
            for j in range(self.n):
                color = self.board_colors[i][j]
                if color not in color_to_zone:
                    color_to_zone[color] = zone_counter
                    zone_counter += 1
                row.append(color_to_zone[color])
            board.append(row)

        solver = QueenSolver(board)
        queens_positions = solver.solve()

        if queens_positions:
            for col, row in enumerate(queens_positions):
                self.board_buttons[row][col].config(text='Q', fg='black', font=('Arial', 9, 'bold'))
        else:
            messagebox.showinfo("No Solution", "No solution exists for the current board configuration.")
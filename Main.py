import tkinter as tk
from Board import Board

class MainApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("N-Queens with Regions Solver")
        
        #Ukuran window
        self.root.geometry("400x300+100+100")  
        self.root.minsize(300, 200)  

        tk.Label(self.root, text="Enter the size of the board (N):").pack()
        self.size_entry = tk.Entry(self.root)
        self.size_entry.pack()

        tk.Button(self.root, text="Enter Board", command=self.create_board_input).pack()
        tk.Button(self.root, text="Exit", command=self.root.destroy).pack()

        self.root.mainloop()

    def create_board_input(self):
        n = int(self.size_entry.get())
        Board(self.root, n)

if __name__ == "__main__":
    app = MainApp()
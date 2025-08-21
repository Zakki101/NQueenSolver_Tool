class QueenSolver:
    def __init__(self, board):
        self.board = board
        self.n = len(board)

    def is_safe(self, queens_pos, row, col):
        for i in range(col):
            if queens_pos[i] == row:  # Check if there is a queen in the same row
                return False
            if abs(queens_pos[i] - row) == abs(i - col):  # Check diagonals
                if abs(queens_pos[i] - row) == 1:  # Queens cannot be adjacent diagonally
                    return False
        return True

    def solve_nqueens_util(self, queens_pos, col, regions_used):
        if col >= self.n:
            return True

        for i in range(self.n):
            region = self.board[i][col]
            if region not in regions_used and self.is_safe(queens_pos, i, col):
                queens_pos[col] = i
                regions_used.add(region)

                if self.solve_nqueens_util(queens_pos, col + 1, regions_used):
                    return True

                queens_pos[col] = -1  # Backtrack
                regions_used.remove(region)

        return False

    def solve(self):
        queens_pos = [-1] * self.n
        regions_used = set()

        if self.solve_nqueens_util(queens_pos, 0, regions_used):
            return queens_pos
        return None
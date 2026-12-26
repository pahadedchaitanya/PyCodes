class Queen:
    def __init__(self, n):
#   def solveNQueen(self, n):
        self.n = n
        self.board = [["."] * n for i in range(n)]
        if n % 2 == 0:
            self.evenQueen(n)
        else:
            self.oddQueen(n)
        #return self.board
        self.display()

    def evenQueen(self, n):
        if n == 0 or n == 2:
            board = []
        a = []
        for i in range(2, n + 1, 2):
            a.append(i)
        for i in range(1, n + 1, 2):
            a.append(i)
        for i in range(n):
            self.board[i][a[i] - 1] = "Q"

    def oddQueen(self, n):
        a = []
        for i in range(1, n + 1, 2):
            a.append(i)
        for i in range(2, n + 1, 2):
            a.append(i)
        for i in range(n):
            self.board[i][a[i] - 1] = "Q"

    def display(self):
        for i in self.board:
            print(" ".join(i))

class NQueenSolution:
    def __init__(self, n):
        self.n = n
        self.board = [["."] * n for i in range(n)]
        self.solveNQueens()

    def solveNQueens(self):
        col = set()
        diag1 = set()
        diag2 = set()

        def backtrack(r):
            if r == self.n:
                self.display()
                print()
                return True

            for c in range(self.n):
                if c in col or (r - c) in diag1 or (r + c) in diag2:
                    continue

                self.board[r][c] = "Q"
                col.add(c)
                diag1.add(r - c)
                diag2.add(r + c)

                if backtrack(r + 1):
                    return True

                self.board[r][c] = "."
                col.remove(c)
                diag1.remove(r - c)
                diag2.remove(r + c)

            return False
        backtrack(0)

    def display(self):
        for i in self.board:
            print(" ".join(i))


class NQueen:
    if __name__ == "__main__":
        q = NQueenSolution(5)
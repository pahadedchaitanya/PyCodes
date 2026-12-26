class Solution:
    def solveNQueens(self, n):
        ans = []
        board = [["."] * n for i in range(n)]
        col = set()
        diag1 = set()
        diag2 = set()
        def backtrack(r):
            if r == n:
                temp = []
                for i in board:
                    temp.append("".join(i))
                ans.append(temp)
                return
            for c in range(n):
                if c in col or (r - c) in diag1 or (r + c) in diag2:
                    continue
                board[r][c] = "Q"
                col.add(c)
                diag1.add(r - c)
                diag2.add(r + c)
                backtrack(r + 1)
                board[r][c] = "."
                col.remove(c)
                diag1.remove(r - c)
                diag2.remove(r + c)
        backtrack(0)
        return ans

def display(board):
    for i in board:
        print(" ".join(i))

nqueen = Solution()
a = nqueen.solveNQueens(5)
display(a)
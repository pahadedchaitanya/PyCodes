class IslandNavigation:
    def numIslands(self, grid: list[list[str]]) -> int:
        count = 0
        for row in range(len(grid)):
            for col in range(len(grid[row])):
                if grid[row][col] == '1':
                    count += 1
                    self.dfs(grid, row, col)
        return count

    def dfs(self, grid , row, col):

        if( row < 0 or row >= len(grid) or col < 0 or col >= len(grid[0])):return

        elif grid[row][col] == '0': return

        else:
            grid[row][col] = '0'
            self.dfs(grid, row-1, col)
            self.dfs(grid, row + 1, col)
            self.dfs(grid, row , col + 1)
            self.dfs(grid, row , col - 1)

class Navigator:
    def __init__(self):
        self.main()

    def main(self):
        world = [
                    ["1","1","1","1","0"],
                    ["1","1","0","1","0"],
                    ["1","1","0","0","0"],
                    ["0","0","0","0","0"]
                ]

        navigator = IslandNavigation()
        count = navigator.numIslands(world)
        print(count)

if __name__ == "__main__":
    Navigator()
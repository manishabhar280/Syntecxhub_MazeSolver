class Maze:
    def __init__(self, grid):
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0])

    def is_valid(self, x, y):
        return (
            0 <= x < self.rows and
            0 <= y < self.cols and
            self.grid[x][y] != '#'
        )

    def neighbors(self, x, y):
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        result = []

        for dx, dy in directions:
            nx = x + dx
            ny = y + dy

            if self.is_valid(nx, ny):
                result.append((nx, ny))

        return result
print("Main.py Started")
import heapq

# Manhattan Distance Heuristic
def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


# A* Search Algorithm
def a_star(grid, start, goal):
    rows = len(grid)
    cols = len(grid[0])

    open_set = []
    heapq.heappush(open_set, (0, start))

    came_from = {}

    g_score = {start: 0}
    f_score = {start: heuristic(start, goal)}

    while open_set:
        current = heapq.heappop(open_set)[1]

        if current == goal:
            path = []

            while current in came_from:
                path.append(current)
                current = came_from[current]

            path.append(start)
            path.reverse()
            return path

        x, y = current

        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx = x + dx
            ny = y + dy

            if (
                0 <= nx < rows
                and 0 <= ny < cols
                and grid[nx][ny] != "#"
            ):

                neighbor = (nx, ny)

                tentative_g = g_score[current] + 1

                if neighbor not in g_score or tentative_g < g_score[neighbor]:

                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g
                    f_score[neighbor] = tentative_g + heuristic(
                        neighbor, goal
                    )

                    heapq.heappush(
                        open_set,
                        (f_score[neighbor], neighbor)
                    )

    return None


# Maze
grid = [
    ['S', '.', '.', '#', '.', '.'],
    ['#', '#', '.', '#', '.', '.'],
    ['.', '.', '.', '.', '#', '.'],
    ['.', '#', '#', '.', '.', '.'],
    ['.', '.', '.', '#', '.', 'G']
]

start = (0, 0)
goal = (4, 5)

print("Running A* Search...\n")

path = a_star(grid, start, goal)

if path:
    print("Shortest Path Found!\n")

    for x, y in path:
        if grid[x][y] not in ('S', 'G'):
            grid[x][y] = '*'

else:
    print("No Path Exists")

print("Final Maze:\n")

for row in grid:
    print(" ".join(row))
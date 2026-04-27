import heapq
from collections import deque
import time


grid = [
    [0, 0, 0, 0, 0],
    [1, 1, 0, 1, 0],
    [0, 0, 0, 1, 0],
    [0, 1, 1, 0, 0],
    [0, 0, 0, 0, 0]
]

start = (0, 0)
goal = (4, 4)

moves = [(-1,0), (1,0), (0,-1), (0,1)]

def is_valid(x, y):
    return 0 <= x < len(grid) and 0 <= y < len(grid[0]) and grid[x][y] == 0



def bfs(start, goal):
    queue = deque([(start, [start])])
    visited = set()

    while queue:
        (x, y), path = queue.popleft()

        if (x, y) == goal:
            return path

        for dx, dy in moves:
            nx, ny = x + dx, y + dy

            if is_valid(nx, ny) and (nx, ny) not in visited:
                visited.add((nx, ny))
                queue.append(((nx, ny), path + [(nx, ny)]))

    return None



def dfs(start, goal):
    stack = [(start, [start])]
    visited = set()

    while stack:
        (x, y), path = stack.pop()

        if (x, y) == goal:
            return path

        for dx, dy in moves:
            nx, ny = x + dx, y + dy

            if is_valid(nx, ny) and (nx, ny) not in visited:
                visited.add((nx, ny))
                stack.append(((nx, ny), path + [(nx, ny)]))

    return None



def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def astar(start, goal):
    pq = []
    heapq.heappush(pq, (0, start, [start]))
    visited = set()

    while pq:
        cost, (x, y), path = heapq.heappop(pq)

        if (x, y) == goal:
            return path

        if (x, y) in visited:
            continue
        visited.add((x, y))

        for dx, dy in moves:
            nx, ny = x + dx, y + dy

            if is_valid(nx, ny):
                new_cost = len(path) + heuristic((nx, ny), goal)
                heapq.heappush(pq, (new_cost, (nx, ny), path + [(nx, ny)]))

    return None



def print_grid(path):
    for i in range(len(grid)):
        row = ""
        for j in range(len(grid[0])):
            if (i, j) == start:
                row += "S "
            elif (i, j) == goal:
                row += "G "
            elif (i, j) in path:
                row += "* "
            elif grid[i][j] == 1:
                row += "X "
            else:
                row += ". "
        print(row)
    print("\n")



for name, func in [("BFS", bfs), ("DFS", dfs), ("A*", astar)]:
    print(f"\n=== {name} ===")
    
    inicio = time.time()
    path = func(start, goal)
    fin = time.time()

    if path:
        print(f"Tiempo: {(fin - inicio)*1000:.2f} ms")
        print(f"Longitud del camino: {len(path)}")
        print("Camino:", path)
        print("\nMapa:")
        print_grid(path)
    else:
        print("No encontró solución")
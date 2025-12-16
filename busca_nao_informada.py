"""
busca_nao_informada.py
Implementa BFS e DFS para encontrar caminho em grade 2D com obstáculos.

Uso:
    python busca_nao_informada.py
Funções:
    bfs(grid, start, goal)
    dfs(grid, start, goal)  # versão iterativa para evitar recursion limit
"""
from collections import deque

def neighbors(pos, grid):
    rows, cols = len(grid), len(grid[0])
    r, c = pos
    for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
        nr, nc = r+dr, c+dc
        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0:
            yield (nr, nc)

def bfs(grid, start, goal):
    queue = deque([start])
    came_from = {start: None}
    while queue:
        current = queue.popleft()
        if current == goal:
            path = []
            while current:
                path.append(current)
                current = came_from[current]
            return list(reversed(path))
        for n in neighbors(current, grid):
            if n not in came_from:
                came_from[n] = current
                queue.append(n)
    return None

def dfs(grid, start, goal):
    stack = [start]
    came_from = {start: None}
    visited = set([start])
    while stack:
        current = stack.pop()
        if current == goal:
            path = []
            while current:
                path.append(current)
                current = came_from[current]
            return list(reversed(path))
        for n in neighbors(current, grid):
            if n not in visited:
                visited.add(n)
                came_from[n] = current
                stack.append(n)
    return None

if __name__ == '__main__':
    grid = [
        [0,0,0],
        [0,1,0],
        [0,0,0]
    ]
    start = (0,0); goal = (2,2)
    print("BFS:", bfs(grid,start,goal))
    print("DFS:", dfs(grid,start,goal))

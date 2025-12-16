"""
busca_informada_astar.py
Implementação do algoritmo A* para caminho em grade 2D com obstáculos.

Uso:
    python busca_informada_astar.py
Ou importar a função find_path(grid, start, goal, heuristic='manhattan')

Entrada:
    grid: lista de listas (0 = livre, 1 = obstáculo)
    start, goal: tuplas (row, col)

Saída:
    lista de células do caminho (inclusive start e goal) ou None se não achar.
"""
import heapq
import math

def heuristic(a, b, kind='manhattan'):
    (x1, y1), (x2, y2) = a, b
    if kind == 'euclidean':
        return math.hypot(x1 - x2, y1 - y2)
    # padrão: manhattan
    return abs(x1 - x2) + abs(y1 - y2)

def neighbors(pos, grid):
    rows, cols = len(grid), len(grid[0])
    (r, c) = pos
    for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
        nr, nc = r+dr, c+dc
        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0:
            yield (nr, nc)

def reconstruct(came_from, current):
    path = [current]
    while current in came_from:
        current = came_from[current]
        path.append(current)
    return list(reversed(path))

def a_star(grid, start, goal, heuristic_kind='manhattan'):
    open_set = []
    heapq.heappush(open_set, (0 + heuristic(start, goal, heuristic_kind), 0, start))
    came_from = {}
    g_score = {start: 0}
    closed = set()

    while open_set:
        _, current_g, current = heapq.heappop(open_set)
        if current == goal:
            return reconstruct(came_from, current)
        if current in closed:
            continue
        closed.add(current)
        for n in neighbors(current, grid):
            tentative_g = g_score[current] + 1
            if tentative_g < g_score.get(n, float('inf')):
                came_from[n] = current
                g_score[n] = tentative_g
                f = tentative_g + heuristic(n, goal, heuristic_kind)
                heapq.heappush(open_set, (f, tentative_g, n))
    return None

# Exemplo de uso rápido (executável)
if __name__ == '__main__':
    # 0 = livre, 1 = obstáculo
    grid = [
        [0,0,0,0,0],
        [0,1,1,1,0],
        [0,0,0,1,0],
        [0,1,0,0,0],
        [0,0,0,0,0],
    ]
    start = (0,0)
    goal = (4,4)
    path = a_star(grid, start, goal, heuristic_kind='manhattan')
    print("Caminho encontrado:" , path)

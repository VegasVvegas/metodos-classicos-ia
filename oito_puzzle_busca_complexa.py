"""
oito_puzzle_busca_complexa.py
Resolve 8-puzzle com A* e IDA*.
Formato do estado: tupla de 9 inteiros (0 = espaço em branco)
Exemplo: goal = (1,2,3,4,5,6,7,8,0)
"""
import math
import heapq
import time

goal = (1,2,3,4,5,6,7,8,0)

def manhattan(state):
    dist = 0
    for i, v in enumerate(state):
        if v == 0: continue
        target_idx = v - 1
        r1, c1 = divmod(i, 3)
        r2, c2 = divmod(target_idx, 3)
        dist += abs(r1 - r2) + abs(c1 - c2)
    return dist

def neighbors(state):
    i = state.index(0)
    r, c = divmod(i, 3)
    moves = []
    for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
        nr, nc = r+dr, c+dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            j = nr*3 + nc
            new_state = list(state)
            new_state[i], new_state[j] = new_state[j], new_state[i]
            moves.append(tuple(new_state))
    return moves

def a_star(start):
    start_time = time.time()
    open_heap = [(manhattan(start), 0, start)]
    g = {start: 0}
    came = {}
    expanded = 0
    while open_heap:
        f, cost, state = heapq.heappop(open_heap)
        expanded += 1
        if state == goal:
            # reconstruct
            path = []
            cur = state
            while cur in came:
                path.append(cur)
                cur = came[cur]
            path.append(start)
            return list(reversed(path)), expanded, time.time() - start_time
        for n in neighbors(state):
            ng = g[state] + 1
            if ng < g.get(n, math.inf):
                g[n] = ng
                came[n] = state
                heapq.heappush(open_heap, (ng + manhattan(n), ng, n))
    return None, expanded, time.time() - start_time

# IDA*
def ida_star(start):
    start_time = time.time()
    bound = manhattan(start)
    path = [start]
    expanded = 0

    def search(g, bound):
        nonlocal expanded
        state = path[-1]
        f = g + manhattan(state)
        if f > bound:
            return f
        if state == goal:
            return 'FOUND'
        min_t = math.inf
        for n in neighbors(state):
            if n in path: continue
            path.append(n)
            expanded += 1
            t = search(g+1, bound)
            if t == 'FOUND':
                return 'FOUND'
            if t < min_t:
                min_t = t
            path.pop()
        return min_t

    while True:
        t = search(0, bound)
        if t == 'FOUND':
            return path.copy(), expanded, time.time() - start_time
        if t == math.inf:
            return None, expanded, time.time() - start_time
        bound = t

if __name__ == '__main__':
    # Exemplo inicial (moderadamente difícil)
    start = (2,8,3,1,6,4,7,0,5)
    print("A*...")
    pathA, expA, tA = a_star(start)
    print("A* resolveu em", tA, "s, nós expandidos:", expA, "movimentos:", len(pathA)-1 if pathA else None)
    print("IDA*...")
    pathI, expI, tI = ida_star(start)
    print("IDA* resolveu em", tI, "s, nós expandidos:", expI, "movimentos:", len(pathI)-1 if pathI else None)

"""
csp_map_coloring.py
Resolve um problema de coloração de mapa via CSP usando backtracking com MRV e forward checking.

Entrada de exemplo:
    variables = ['A','B','C','D']
    neighbors = {'A':['B','C'], 'B':['A','C','D'], ...}
    colors = ['red','green','blue']
Uso:
    python csp_map_coloring.py
"""
import copy

def select_unassigned_var(domains, assignment):
    # MRV: menor domínio não atribuído
    unassigned = [v for v in domains if v not in assignment]
    return min(unassigned, key=lambda v: len(domains[v]))

def consistent(var, value, assignment, neighbors):
    for n in neighbors.get(var, []):
        if n in assignment and assignment[n] == value:
            return False
    return True

def forward_check(domains, var, value, neighbors):
    # reduz domínios de vizinhos; retorna new_domains ou None se inconsistente
    new_domains = copy.deepcopy(domains)
    for n in neighbors.get(var, []):
        if value in new_domains[n]:
            new_domains[n].remove(value)
            if not new_domains[n]:
                return None
    return new_domains

def backtrack(domains, neighbors, assignment={}):
    if set(assignment.keys()) == set(domains.keys()):
        return assignment
    var = select_unassigned_var(domains, assignment)
    for value in list(domains[var]):
        if consistent(var, value, assignment, neighbors):
            new_domains = forward_check(domains, var, value, neighbors)
            if new_domains is None:
                continue
            assignment[var] = value
            result = backtrack(new_domains, neighbors, assignment)
            if result:
                return result
            del assignment[var]
    return None

if __name__ == '__main__':
    variables = ['WA','NT','SA','Q','NSW','V','T']
    neighbors = {
        'WA':['NT','SA'],
        'NT':['WA','SA','Q'],
        'SA':['WA','NT','Q','NSW','V'],
        'Q':['NT','SA','NSW'],
        'NSW':['Q','SA','V'],
        'V':['SA','NSW'],
        'T':[]
    }
    colors = ['red','green','blue']
    domains = {v: list(colors) for v in variables}
    sol = backtrack(domains, neighbors, {})
    print("Solução:", sol)

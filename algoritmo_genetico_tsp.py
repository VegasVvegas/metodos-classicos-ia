"""
algoritmo_genetico_tsp.py
Algoritmo genético simples para TSP.

Uso:
    python algoritmo_genetico_tsp.py
Ou importar run_ga(cities, pop_size, gens, ...)
"""
import random
import math

def distance(a, b):
    return math.hypot(a[0]-b[0], a[1]-b[1])

def total_distance(tour, cities):
    d = 0
    for i in range(len(tour)):
        d += distance(cities[tour[i]], cities[tour[(i+1)%len(tour)]])
    return d

def random_tour(n):
    t = list(range(n))
    random.shuffle(t)
    return t

def order_crossover(a, b):
    n = len(a)
    i, j = sorted(random.sample(range(n), 2))
    child = [-1]*n
    child[i:j+1] = a[i:j+1]
    ptr = 0
    for x in b:
        if x not in child:
            while child[ptr] != -1:
                ptr += 1
            child[ptr] = x
    return child

def swap_mutation(tour, rate=0.02):
    if random.random() < rate:
        i, j = random.sample(range(len(tour)), 2)
        tour[i], tour[j] = tour[j], tour[i]

def tournament_selection(pop, fitnesses, k=3):
    selected = random.sample(range(len(pop)), k)
    best = min(selected, key=lambda i: fitnesses[i])
    return pop[best]

def run_ga(cities, pop_size=50, gens=200, mut_rate=0.05):
    n = len(cities)
    pop = [random_tour(n) for _ in range(pop_size)]
    fitnesses = [total_distance(t, cities) for t in pop]
    best = min(range(pop_size), key=lambda i: fitnesses[i])
    best_tour = pop[best]
    for g in range(gens):
        new_pop = []
        for _ in range(pop_size):
            p1 = tournament_selection(pop, fitnesses)
            p2 = tournament_selection(pop, fitnesses)
            child = order_crossover(p1, p2)
            swap_mutation(child, mut_rate)
            new_pop.append(child)
        pop = new_pop
        fitnesses = [total_distance(t, cities) for t in pop]
        cur_best = min(range(pop_size), key=lambda i: fitnesses[i])
        if fitnesses[cur_best] < total_distance(best_tour, cities):
            best_tour = pop[cur_best]
    return best_tour, total_distance(best_tour, cities)

if __name__ == '__main__':
    # exemplo de 10 cidades aleatórias
    random.seed(42)
    cities = [(random.random()*100, random.random()*100) for _ in range(10)]
    best, dist = run_ga(cities, pop_size=100, gens=300, mut_rate=0.1)
    print("Melhor rota:", best)
    print("Distância total aproximada:", dist)

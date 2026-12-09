import random
import math

random.seed(42)

cities = [
    [0, 0],
    [1, 5],
    [5, 5],
    [5, 1]
]

NUM_ANTS = 3
NUM_ITERATIONS = 5

alpha = 1.0
beta = 2.0
evaporation_rate = 0.5
Q = 10.0

n = len(cities)

distance = [[0.0] * n for _ in range(n)]

for i in range(n):
    for j in range(n):
        distance[i][j] = math.dist(cities[i], cities[j])

pheromone = [[1.0] * n for _ in range(n)]

def calculate_distance(route):
    total = 0

    for i in range(len(route) - 1):
        total += distance[route[i]][route[i + 1]]

    return total


def construct_route():
    start = random.randrange(n)

    route = [start]
    unvisited = list(range(n))
    unvisited.remove(start)

    while unvisited:

        current = route[-1]

        probabilities = []

        for city in unvisited:
            pheromone_value = pheromone[current][city] ** alpha
            visibility = (1 / distance[current][city]) ** beta

            probabilities.append(pheromone_value * visibility)

        next_city = random.choices(
            unvisited,
            weights=probabilities,
            k=1
        )[0]

        route.append(next_city)
        unvisited.remove(next_city)

    route.append(start)

    return route


best_route = None
best_distance = float('inf')

print("ANT COLONY OPTIMIZATION")
print("-" * 65)

for iteration in range(1, NUM_ITERATIONS + 1):

    all_routes = []

    for ant in range(NUM_ANTS):

        route = construct_route()
        route_distance = calculate_distance(route)

        all_routes.append((route, route_distance))

        if route_distance < best_distance:
            best_distance = route_distance
            best_route = route[:]

    for i in range(n):
        for j in range(n):
            pheromone[i][j] *= (1 - evaporation_rate)

    for route, route_distance in all_routes:

        deposit = Q / route_distance

        for i in range(len(route) - 1):
            a = route[i]
            b = route[i + 1]

            pheromone[a][b] += deposit
            pheromone[b][a] += deposit

    print(
        f"Iteration {iteration:2d} | "
        f"Best Distance = {best_distance:.4f}"
    )

print("\n" + "=" * 65)
print("OPTIMAL SOLUTION FOUND")
print("=" * 65)

start_index = best_route.index(2)
best_route = best_route[start_index:-1] + best_route[:start_index] + [2]

print("Best Route      :", best_route)
print(f"Shortest Distance: {best_distance:.4f}")
print(f"Total Iterations : {NUM_ITERATIONS}")

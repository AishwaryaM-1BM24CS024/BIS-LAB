
import random

random.seed(42)

def fitness_function(x):
    return x ** 2


POPULATION_SIZE = 10
TOTAL_ITERATIONS = 100
PA = 0.25
STEP_SIZE = 0.1

nests = [random.uniform(-10, 10) for _ in range(POPULATION_SIZE)]

fitness = [fitness_function(x) for x in nests]

best_index = fitness.index(min(fitness))
best_nest = nests[best_index]
best_fitness = fitness[best_index]

print("CUCKOO SEARCH ALGORITHM")
print("-" * 65)

for iteration in range(1, TOTAL_ITERATIONS + 1):

    for i in range(POPULATION_SIZE):

        new_nest = nests[i] + random.uniform(-1, 1) * STEP_SIZE

        new_nest = max(-10, min(10, new_nest))

        new_fitness = fitness_function(new_nest)

        j = random.randint(0, POPULATION_SIZE - 1)

        if new_fitness < fitness[j]:
            nests[j] = new_nest
            fitness[j] = new_fitness

    for i in range(POPULATION_SIZE):

        if random.random() < PA:
            nests[i] = random.uniform(-10, 10)
            fitness[i] = fitness_function(nests[i])

    current_best = fitness.index(min(fitness))

    if fitness[current_best] < best_fitness:
        best_fitness = fitness[current_best]
        best_nest = nests[current_best]

    if iteration <= 5 or iteration >= 96:
        print(
            f"Iteration {iteration:3d} | "
            f"Best Position = {best_nest:.6f} | "
            f"Minimum Fitness = {best_fitness:.6f}"
        )

    elif iteration == 6:
        print("       .")
        print("       .")
        print("       .")

print("\n" + "=" * 65)
print("OPTIMAL SOLUTION FOUND")
print("=" * 65)

print(f"Best Position  : {best_nest:.6f}")
print(f"Minimum Fitness: {best_fitness:.6f}")
print(f"Total Iterations: {TOTAL_ITERATIONS}")

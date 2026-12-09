
import random

random.seed(42)

def fitness_function(x):
    return sum(value ** 2 for value in x)


POPULATION_SIZE = 10
DIMENSIONS = 2
TOTAL_ITERATIONS = 100

wolves = [
    [random.uniform(-10, 10) for _ in range(DIMENSIONS)]
    for _ in range(POPULATION_SIZE)
]

best_position = min(wolves, key=fitness_function)[:]
best_fitness = fitness_function(best_position)

print("GREY WOLF OPTIMIZER")
print("-" * 65)

for iteration in range(TOTAL_ITERATIONS):

    sorted_wolves = sorted(wolves, key=fitness_function)

    alpha = sorted_wolves[0]
    beta = sorted_wolves[1]
    delta = sorted_wolves[2]

    a = 2 - 2 * iteration / (TOTAL_ITERATIONS - 1)

    new_wolves = []

    for wolf in wolves:

        new_position = []

        for d in range(DIMENSIONS):

            candidates = []

            for leader in [alpha, beta, delta]:

                r1 = random.random()
                r2 = random.random()

                A = 2 * a * r1 - a
                C = 2 * r2

                D = abs(C * leader[d] - wolf[d])

                candidates.append(leader[d] - A * D)

            new_position.append(sum(candidates) / 3)

        new_wolves.append(new_position)

    wolves = new_wolves

    current_best = min(wolves, key=fitness_function)

    if fitness_function(current_best) < best_fitness:
        best_position = current_best[:]
        best_fitness = fitness_function(best_position)

    current_iteration = iteration + 1

    if current_iteration <= 5 or current_iteration >= 96:
        print(
            f"Iteration {current_iteration:3d} | "
            f"Best Fitness = {best_fitness:.6f}"
        )

    elif current_iteration == 6:
        print("       .")
        print("       .")
        print("       .")

print("\n" + "=" * 65)
print("OPTIMAL SOLUTION FOUND")
print("=" * 65)

print("Best Position  :", best_position)
print(f"Minimum Fitness: {best_fitness:.6f}")
print(f"Total Iterations: {TOTAL_ITERATIONS}")

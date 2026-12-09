
import random

random.seed(42)

def decode(chromosome):
    values = []

    for i in range(2):

        binary = ''.join(
            map(str, chromosome[i * 10:(i + 1) * 10])
        )

        value = -10 + int(binary, 2) * (20 / 1023)

        values.append(value)

    return values


def fitness_function(chromosome):
    position = decode(chromosome)
    return sum(value ** 2 for value in position)


POPULATION_SIZE = 40
CHROMOSOME_LENGTH = 20
TOTAL_GENERATIONS = 100

CROSSOVER_RATE = 0.8
MUTATION_RATE = 0.01

population = [
    [random.randint(0, 1) for _ in range(CHROMOSOME_LENGTH)]
    for _ in range(POPULATION_SIZE)
]

best_chromosome = min(population, key=fitness_function)[:]

print("GENE EXPRESSION ALGORITHM")
print("-" * 65)

for generation in range(1, TOTAL_GENERATIONS + 1):

    new_population = []

    elite = min(population, key=fitness_function)
    new_population.append(elite[:])

    while len(new_population) < POPULATION_SIZE:

        parent1 = min(
            random.sample(population, 3),
            key=fitness_function
        )

        parent2 = min(
            random.sample(population, 3),
            key=fitness_function
        )

        child1 = parent1[:]
        child2 = parent2[:]

        if random.random() < CROSSOVER_RATE:

            point = random.randint(1, CHROMOSOME_LENGTH - 1)

            child1 = parent1[:point] + parent2[point:]
            child2 = parent2[:point] + parent1[point:]

        for child in [child1, child2]:

            for i in range(CHROMOSOME_LENGTH):

                if random.random() < MUTATION_RATE:
                    child[i] = 1 - child[i]

            new_population.append(child)

            if len(new_population) >= POPULATION_SIZE:
                break

    population = new_population[:POPULATION_SIZE]

    current_best = min(population, key=fitness_function)

    if fitness_function(current_best) < fitness_function(best_chromosome):
        best_chromosome = current_best[:]

    best_position = decode(best_chromosome)
    best_fitness = fitness_function(best_chromosome)

    if generation <= 5 or generation >= 96:

        print(
            f"Generation {generation:3d} | "
            f"Minimum Fitness = {best_fitness:.8f}"
        )

    elif generation == 6:
        print("       .")
        print("       .")
        print("       .")

print("\n" + "=" * 65)
print("OPTIMAL SOLUTION FOUND")
print("=" * 65)

print("Best Chromosome :", ''.join(map(str, best_chromosome)))
print("Best Position   :", best_position)
print(f"Minimum Fitness : {best_fitness:.8f}")
print(f"Total Generations: {TOTAL_GENERATIONS}")

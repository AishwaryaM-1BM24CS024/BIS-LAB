
import random
import math

random.seed(42)

def fitness_function(x):
    return x * math.sin(10 * math.pi * x) + 1


def decode(chromosome):
    binary = ''.join(map(str, chromosome))
    return int(binary, 2) / 1023


def calculate_fitness(chromosome):
    x = decode(chromosome)
    return fitness_function(x)


POPULATION_SIZE = 50
CHROMOSOME_LENGTH = 10
TOTAL_GENERATIONS = 100

CROSSOVER_RATE = 0.8
MUTATION_RATE = 0.05

population = [
    [random.randint(0, 1) for _ in range(CHROMOSOME_LENGTH)]
    for _ in range(POPULATION_SIZE)
]

print("GENETIC ALGORITHM")
print("-" * 65)

for generation in range(1, TOTAL_GENERATIONS + 1):

    new_population = []

    elite = max(population, key=calculate_fitness)
    new_population.append(elite[:])

    while len(new_population) < POPULATION_SIZE:

        parent1 = max(
            random.sample(population, 3),
            key=calculate_fitness
        )

        parent2 = max(
            random.sample(population, 3),
            key=calculate_fitness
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

    population = new_population

    best_chromosome = max(population, key=calculate_fitness)

    best_position = decode(best_chromosome)
    best_fitness = fitness_function(best_position)

    if generation <= 4 or generation >= 99:

        print(
            f"Generation {generation:3d} | "
            f"Best Position = {best_position:.6f} | "
            f"Maximum Fitness = {best_fitness:.6f}"
        )

    elif generation == 5:
        print("       .")
        print("       .")
        print("       .")

print("\n" + "=" * 65)
print("OPTIMAL SOLUTION FOUND")
print("=" * 65)

print("Best Chromosome :", ''.join(map(str, best_chromosome)))
print(f"Best Position   : {best_position:.6f}")
print(f"Maximum Fitness : {best_fitness:.6f}")
print(f"Total Generations: {TOTAL_GENERATIONS}")

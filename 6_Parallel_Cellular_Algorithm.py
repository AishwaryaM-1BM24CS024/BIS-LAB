
import random

random.seed(42)

def fitness_function(x):
    return sum(value ** 2 for value in x)


ROWS = 5
COLS = 5
DIMENSIONS = 2
TOTAL_ITERATIONS = 100

grid = [
    [
        [random.uniform(-10, 10) for _ in range(DIMENSIONS)]
        for j in range(COLS)
    ]
    for i in range(ROWS)
]

print("PARALLEL CELLULAR ALGORITHM")
print("-" * 65)

for iteration in range(1, TOTAL_ITERATIONS + 1):

    new_grid = [[None] * COLS for _ in range(ROWS)]

    for i in range(ROWS):
        for j in range(COLS):

            neighbors = []

            for di in [-1, 0, 1]:
                for dj in [-1, 0, 1]:

                    ni = i + di
                    nj = j + dj

                    if 0 <= ni < ROWS and 0 <= nj < COLS:
                        neighbors.append(grid[ni][nj])

            best_neighbor = min(neighbors, key=fitness_function)

            new_position = []

            for d in range(DIMENSIONS):

                value = (
                    0.8 * grid[i][j][d]
                    + 0.2 * best_neighbor[d]
                )

                new_position.append(value)

            new_grid[i][j] = new_position

    grid = new_grid

    best_cell = min(
        [cell for row in grid for cell in row],
        key=fitness_function
    )

    best_fitness = fitness_function(best_cell)

    if iteration <= 5 or iteration >= 96:

        print(
            f"Iteration {iteration:3d} | "
            f"Best Fitness = {best_fitness:.8f}"
        )

    elif iteration == 6:
        print("       .")
        print("       .")
        print("       .")

print("\n" + "=" * 65)
print("OPTIMAL SOLUTION FOUND")
print("=" * 65)

print("Best Position  :", best_cell)
print(f"Minimum Fitness: {best_fitness:.8f}")
print(f"Total Iterations: {TOTAL_ITERATIONS}")

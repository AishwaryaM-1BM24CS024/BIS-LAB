
def fitness_function(x):
    return -(x ** 2) + (5 * x) + 20


w = 0.7
c1 = 1.5
c2 = 1.5

positions = [-9.6, -6.0, -2.6, -1.1, 0.6, 2.3, 2.8, 8.3, 10.0]
velocities = [0.0] * 9

pbest_positions = positions[:]
pbest_scores = [fitness_function(x) for x in positions]

gbest_position = max(pbest_positions, key=fitness_function)

TOTAL_ITERATIONS = 100

print("INITIAL POPULATION")
for i in range(len(positions)):
    print(f"Particle {i+1}: Position = {positions[i]:.4f}, Fitness = {fitness_function(positions[i]):.4f}")

print("\nPSO ITERATION RESULTS")
print("-" * 65)

for it in range(1, TOTAL_ITERATIONS + 1):

    r1, r2 = 0.5, 0.5

    for idx in range(9):

        x_current = positions[idx]
        v_current = velocities[idx]

        pbest_x = pbest_positions[idx]

        v_next = (
            w * v_current
            + c1 * r1 * (pbest_x - x_current)
            + c2 * r2 * (gbest_position - x_current)
        )

        velocities[idx] = v_next

        x_next = x_current + v_next
        positions[idx] = x_next

        new_score = fitness_function(x_next)

        if new_score > pbest_scores[idx]:
            pbest_scores[idx] = new_score
            pbest_positions[idx] = x_next

    gbest_position = max(pbest_positions, key=fitness_function)

    if it <= 5 or it >= 96:
        print(
            f"Iteration {it:3d} | "
            f"Best Position = {gbest_position:10.6f} | "
            f"Maximum Fitness = {fitness_function(gbest_position):10.6f}"
        )

print("\n" + "=" * 65)
print("OPTIMAL SOLUTION FOUND")
print("=" * 65)

print(f"Best Position  : {gbest_position:.6f}")
print(f"Maximum Fitness: {fitness_function(gbest_position):.6f}")
print(f"Total Iterations: {TOTAL_ITERATIONS}")

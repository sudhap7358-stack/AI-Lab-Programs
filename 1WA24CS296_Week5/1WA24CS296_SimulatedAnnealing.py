

import random
import math


# Calculate the number of attacking queen pairs
def calculate_cost(state):
    n = len(state)
    cost = 0

    for i in range(n):
        for j in range(i + 1, n):
            if (state[i] == state[j] or
                    abs(state[i] - state[j]) == abs(i - j)):
                cost += 1

    return cost


# Generate a random neighbouring state
def generate_neighbour(state):
    neighbour = state.copy()

    col = random.randint(0, 7)
    new_row = random.randint(0, 7)

    while new_row == state[col]:
        new_row = random.randint(0, 7)

    neighbour[col] = new_row

    return neighbour


# Display the chessboard
def display_board(state):
    for row in range(8):
        for col in range(8):
            if state[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()
    print()


# Simulated Annealing Algorithm
def simulated_annealing():

    # Initial random state
    current = [random.randint(0, 7) for _ in range(8)]

    temperature = 20.0
    cooling_rate = 0.999
    iteration = 0

    print("Initial State:", current)
    print("Initial Cost:", calculate_cost(current))

    while temperature > 0.001 and iteration < 20000:

        current_cost = calculate_cost(current)

        # Check whether goal is reached
        if current_cost == 0:
            break

        # Generate random neighbour
        next_state = generate_neighbour(current)
        next_cost = calculate_cost(next_state)

        # Calculate change in cost
        delta_e = current_cost - next_cost

        # Accept or reject the neighbour
        if delta_e > 0:
            current = next_state

        else:
            probability = math.exp(delta_e / temperature)

            if random.random() < probability:
                current = next_state

        # Decrease temperature
        temperature *= cooling_rate
        iteration += 1

    return current, iteration


# Main Program
print("SIMULATED ANNEALING - 8 QUEENS PROBLEM")

solution, steps = simulated_annealing()

final_cost = calculate_cost(solution)

print("\nFinal State:", solution)
print("Final Cost:", final_cost)

print("\nFinal Chessboard:")
display_board(solution)

print("Iterations:", steps)

if final_cost == 0:
    print("Solution Found Successfully!")
else:
    print("Solution not found. Try running again.")

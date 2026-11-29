

from itertools import combinations



def calculate_cost(state):
    n = len(state)
    cost = 0

    for i in range(n):
        for j in range(i + 1, n):
            if (state[i] == state[j] or
                    abs(state[i] - state[j]) == abs(i - j)):
                cost += 1

    return cost



def generate_neighbours(state):
    neighbours = []

    for i, j in combinations(range(len(state)), 2):
        new_state = state.copy()
        new_state[i], new_state[j] = new_state[j], new_state[i]

        neighbours.append((calculate_cost(new_state), i, j, new_state))

    return neighbours



def display_board(state):
    n = len(state)

    for row in range(n):
        for col in range(n):
            if state[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()
    print()



def hill_climbing(initial_state):
    current = initial_state.copy()
    step = 1

    while True:
        current_cost = calculate_cost(current)

        print("\nStep", step)
        print("Current State:", current)
        print("Current Cost:", current_cost)
        display_board(current)

        if current_cost == 0:
            print("Goal State Reached!")
            return current

        neighbours = generate_neighbours(current)

        print("Neighbour States and Costs:")

        for cost, i, j, state in neighbours:
            print("Swap columns", i, "and", j,
                  ":", state, "Cost =", cost)

        
        best = min(neighbours, key=lambda x: (x[0], x[1], x[2]))

        if best[0] >= current_cost:
            print("\nNo better neighbour found.")
            print("Hill Climbing terminated at local minimum.")
            return current

        current = best[3]
        print("\nSelected Neighbour:", current)
        print("New Cost:", best[0])

        step += 1


# Main Program
print("HILL CLIMBING - N QUEENS PROBLEM")

n = int(input("Enter number of queens: "))

if n < 1:
    print("Invalid number of queens!")

else:
    if n == 4:
        initial_state = [3, 1, 2, 0]
        print("Using initial state:", initial_state)
    else:
        initial_state = list(map(int, input(
            "Enter initial row positions (0-based): "
        ).split()))

    if (len(initial_state) != n or
            sorted(initial_state) != list(range(n))):
        print("Invalid initial state! Enter a permutation of 0 to", n-1)

    else:
        print("\nInitial Board:")
        display_board(initial_state)

        result = hill_climbing(initial_state)

        print("Final State:", result)
        print("Final Cost:", calculate_cost(result))

        if calculate_cost(result) == 0:
            print("Solution Found Successfully!")
        else:
            print("Solution not found.")

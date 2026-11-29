


def get_moves(state):
    moves = []
    zero = state.index(0)
    row, col = divmod(zero, 3)

    directions = [
        (-1, 0, "UP"),
        (1, 0, "DOWN"),
        (0, -1, "LEFT"),
        (0, 1, "RIGHT")
    ]

    for dr, dc, name in directions:
        nr, nc = row + dr, col + dc

        if 0 <= nr < 3 and 0 <= nc < 3:
            new_pos = nr * 3 + nc
            new_state = list(state)

            new_state[zero], new_state[new_pos] = (
                new_state[new_pos], new_state[zero]
            )

            moves.append((tuple(new_state), name))

    return moves


def display(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()


def is_solvable(start, goal):
    def inversions(state):
        tiles = [x for x in state if x != 0]
        count = 0

        for i in range(len(tiles)):
            for j in range(i + 1, len(tiles)):
                if tiles[i] > tiles[j]:
                    count += 1

        return count

    return inversions(start) % 2 == inversions(goal) % 2


def dfs(start, goal):
    stack = [start]
    visited = set()
    parent = {start: None}
    explored = 0

    while stack:
        current = stack.pop()

        if current in visited:
            continue

        visited.add(current)
        explored += 1

        if current == goal:
            path = []
            state = current

            while parent[state] is not None:
                previous, move = parent[state]
                path.append((state, move))
                state = previous

            path.reverse()
            return path, explored

        for next_state, move in get_moves(current):
            if next_state not in visited and next_state not in parent:
                parent[next_state] = (current, move)
                stack.append(next_state)

    return None, explored


print("8 PUZZLE USING DFS")

print("Enter initial state (use 0 for blank):")
start = tuple(map(int, input().split()))

print("Enter goal state:")
goal = tuple(map(int, input().split()))

if len(start) != 9 or len(goal) != 9 or set(start) != set(range(9)) or set(goal) != set(range(9)):
    print("Invalid puzzle input!")
elif not is_solvable(start, goal):
    print("Goal state cannot be reached!")
else:
    print("\nInitial State:")
    display(start)

    result, explored = dfs(start, goal)

    if result is not None:
        print("Goal State Found!")
        print("Number of moves:", len(result))

        for i, (state, move) in enumerate(result, 1):
            print("Step", i, "-", move)
            display(state)

        print("DFS completed successfully!")
    else:
        print("Solution not found!")

    print("States explored:", explored)

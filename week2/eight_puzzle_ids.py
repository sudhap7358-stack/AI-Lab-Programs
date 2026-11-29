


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


def depth_limited_search(state, goal, depth,
                         path_states, path_moves, explored):

    explored[0] += 1

    if state == goal:
        return path_moves.copy()

    if depth == 0:
        return None

    for next_state, move in get_moves(state):

        if next_state not in path_states:
            path_states.add(next_state)
            path_moves.append((move, next_state))

            result = depth_limited_search(
                next_state, goal, depth - 1,
                path_states, path_moves, explored
            )

            if result is not None:
                return result

            path_moves.pop()
            path_states.remove(next_state)

    return None


def ids(start, goal):
    max_depth = 31

    for depth_limit in range(max_depth + 1):

        print("\nSearching with depth limit:", depth_limit)

        visited = {start}
        path = []
        explored = [0]

        result = depth_limited_search(
            start, goal, depth_limit,
            visited, path, explored
        )

        print("States explored:", explored[0])

        if result is not None:
            return result

    return None


print("8 PUZZLE USING ITERATIVE DEEPENING SEARCH")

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

    result = ids(start, goal)

    if result is not None:
        print("\nGoal State Found!")
        print("Number of moves:", len(result))

        for i, (move, state) in enumerate(result, 1):
            print("Step", i, "-", move)
            display(state)

        print("IDS completed successfully!")

    else:
        print("Solution not found within depth limit 31!")

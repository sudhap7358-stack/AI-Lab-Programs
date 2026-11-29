

import heapq
from itertools import count


def heuristic(state, goal):
    distance = 0

    for tile in range(1, 9):
        current_pos = state.index(tile)
        goal_pos = goal.index(tile)

        current_row, current_col = divmod(current_pos, 3)
        goal_row, goal_col = divmod(goal_pos, 3)

        distance += (
            abs(current_row - goal_row) +
            abs(current_col - goal_col)
        )

    return distance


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


def is_solvable(start, goal):
    def inversions(state):
        tiles = [x for x in state if x != 0]
        count_inv = 0

        for i in range(len(tiles)):
            for j in range(i + 1, len(tiles)):
                if tiles[i] > tiles[j]:
                    count_inv += 1

        return count_inv

    return inversions(start) % 2 == inversions(goal) % 2


def astar(start, goal):
    open_list = []
    closed = {}
    g = {start: 0}
    parent = {start: None}
    counter = count()

    h = heuristic(start, goal)

    heapq.heappush(
        open_list, (h, next(counter), start, 0)
    )

    while open_list:
        f, _, current, current_g = heapq.heappop(open_list)

        if current_g != g.get(current):
            continue

        if current in closed and closed[current] <= current_g:
            continue

        if current == goal:
            path = []
            state = current

            while parent[state] is not None:
                previous, move = parent[state]
                path.append((state, move))
                state = previous

            path.reverse()
            return path, len(closed) + 1

        closed[current] = current_g

        for new_state, move in get_moves(current):
            new_g = current_g + 1

            if new_g < g.get(new_state, float("inf")):
                g[new_state] = new_g
                parent[new_state] = (current, move)

                new_h = heuristic(new_state, goal)
                new_f = new_g + new_h

                heapq.heappush(
                    open_list,
                    (new_f, next(counter), new_state, new_g)
                )

    return None, len(closed)


def display(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()


print("A* SEARCH - MANHATTAN DISTANCE HEURISTIC")

try:
    start = tuple(map(int, input(
        "Enter initial state (0 for blank): "
    ).split()))

    goal = tuple(map(int, input(
        "Enter goal state: "
    ).split()))

    if (len(start) != 9 or len(goal) != 9 or
            set(start) != set(range(9)) or
            set(goal) != set(range(9))):
        raise ValueError("Enter digits 0 to 8 exactly once.")

except ValueError as error:
    print("Invalid input:", error)
    raise SystemExit

if not is_solvable(start, goal):
    print("Goal state cannot be reached!")

else:
    print("\nInitial State:")
    display(start)

    result, explored = astar(start, goal)

    if result is not None:
        print("Goal State Found!")
        print("Number of moves:", len(result))

        for i, (state, move) in enumerate(result, 1):
            print("Step", i, "-", move)
            display(state)

        print("A* Search completed successfully!")

    else:
        print("Solution not found!")

    print("States explored:", explored)

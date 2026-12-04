
# Alpha-Beta Pruning Algorithm

# Function to perform Alpha-Beta Pruning
def alpha_beta(node, depth, alpha, beta, maximizing, path):

    # If leaf node is reached
    if isinstance(node, int):
        print("Visited:", path, "Value:", node)
        return node

    if maximizing:
        value = float('-inf')

        for i, child in enumerate(node):
            child_path = path + (" -> Left" if i == 0 else " -> Right")

            value = max(
                value,
                alpha_beta(child, depth + 1, alpha, beta,
                           False, child_path)
            )

            alpha = max(alpha, value)

            # Alpha-Beta cutoff
            if alpha >= beta:
                for remaining in node[i + 1:]:
                    print("Pruned:", collect_leaves(remaining,
                                                    child_path))
                break

        return value

    else:
        value = float('inf')

        for i, child in enumerate(node):
            child_path = path + (" -> Left" if i == 0 else " -> Right")

            value = min(
                value,
                alpha_beta(child, depth + 1, alpha, beta,
                           True, child_path)
            )

            beta = min(beta, value)

            # Alpha-Beta cutoff
            if alpha >= beta:
                for remaining in node[i + 1:]:
                    print("Pruned:", collect_leaves(remaining,
                                                    child_path))
                break

        return value


# Function to collect pruned leaf nodes
def collect_leaves(node, path):
    if isinstance(node, int):
        return path + " -> " + str(node)

    result = []
    for i, child in enumerate(node):
        direction = "Left" if i == 0 else "Right"
        result.extend(
            collect_leaves(child, path + " -> " + direction)
            if isinstance(child, list)
            else [path + " -> " + direction + " -> " + str(child)]
        )

    return result


# Main Program
print("ALPHA-BETA PRUNING")

# Game tree from the given PPT
tree = [
    [
        [10, 9],
        [14, 18]
    ],
    [
        [5, 4],
        [50, 3]
    ]
]

print("\nSearching the game tree...\n")

# Root node is MAX
result = alpha_beta(
    tree,
    0,
    float('-inf'),
    float('inf'),
    True,
    "Root"
)

print("\nOptimal Value of Root Node:", result)

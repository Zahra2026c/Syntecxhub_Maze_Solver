import heapq


# The maze is a small grid: S is the start, G is the goal,
# # marks a wall, and . marks a cell we can walk through.
maze = [
    ["S", ".", ".", "#"],
    ["#", "#", ".", "#"],
    [".", ".", ".", "G"]
]

# Positions are written as (row, column).
start = (0, 0)
goal = (2, 3)


def heuristic(node, goal):
    """Estimate the remaining distance using Manhattan distance."""
    row_distance = abs(node[0] - goal[0])
    col_distance = abs(node[1] - goal[1])
    return row_distance + col_distance


def get_neighbors(node):
    """Return the adjacent cells that are inside the maze and not walls."""
    row, col = node

    # These offsets represent moving up, down, left, and right.
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    neighbors = []

    for row_change, col_change in directions:
        new_row = row + row_change
        new_col = col + col_change

        # First make sure the new position is within the grid.
        inside_maze = (
            0 <= new_row < len(maze)
            and 0 <= new_col < len(maze[0])
        )

        # A wall blocks movement, so only add open cells.
        if inside_maze and maze[new_row][new_col] != "#":
            neighbors.append((new_row, new_col))

    return neighbors


def reconstruct_path(parent, start, goal):
    """Follow parent links from the goal back to the start."""
    path = [goal]
    current = goal

    while current != start:
        current = parent[current]
        path.append(current)

    # We collected the route backwards; put it in travel order.
    path.reverse()
    return path


def a_star(start, goal):
    """Search for a shortest route with A*."""
    # The priority queue always gives us the node with the lowest f-score.
    open_set = []
    heapq.heappush(open_set, (heuristic(start, goal), start))

    # g_score stores the cheapest known cost from the start to each node.
    g_score = {start: 0}

    # parent lets us rebuild the route once we reach the goal.
    parent = {}

    # With this Manhattan heuristic and unit-cost grid moves,
    # a node popped with the best priority can be treated as explored.
    visited = set()

    while open_set:
        current_f, current = heapq.heappop(open_set)

        # The same node can enter the queue more than once.
        if current in visited:
            continue

        visited.add(current)

        if current == goal:
            return reconstruct_path(parent, start, goal)

        for neighbor in get_neighbors(current):
            # Every step to an adjacent cell costs one.
            tentative_g = g_score[current] + 1

            # Keep this route only if it improves the known cost.
            if neighbor not in g_score or tentative_g < g_score[neighbor]:
                g_score[neighbor] = tentative_g
                parent[neighbor] = current

                f_score = tentative_g + heuristic(neighbor, goal)
                heapq.heappush(open_set, (f_score, neighbor))

    # The queue ran out, which means no route was found.
    return None


if __name__ == "__main__":
    path = a_star(start, goal)

    if path is not None:
        print("Shortest path found:")
        print(path)
        print("Path length:", len(path) - 1)
    else:
        print("No path found.")

import heapq


class PuzzleNode:
    def __init__(self, state, parent=None, move=None, g=0, h=0):
        self.state = state
        self.parent = parent
        self.move = move
        self.g = g  # cost from start
        self.h = h  # heuristic cost
        self.f = g + h  # total cost

    def __lt__(self, other):
        return self.f < other.f


def manhattan_distance(state, goal):
    distance = 0
    for i in range(1, 9):  # tiles 1–8
        x1, y1 = divmod(state.index(i), 3)
        x2, y2 = divmod(goal.index(i), 3)
        distance += abs(x1 - x2) + abs(y1 - y2)
    return distance


def get_neighbors(state):
    neighbors = []
    zero_index = state.index(0)
    x, y = divmod(zero_index, 3)
    moves = {
        "Up": (x - 1, y),
        "Down": (x + 1, y),
        "Left": (x, y - 1),
        "Right": (x, y + 1),
    }

    for move, (nx, ny) in moves.items():
        if 0 <= nx < 3 and 0 <= ny < 3:
            new_index = nx * 3 + ny
            new_state = list(state)
            new_state[zero_index], new_state[new_index] = new_state[new_index], new_state[zero_index]
            neighbors.append((tuple(new_state), move))
    return neighbors


def reconstruct_path(node):
    path = []
    while node:
        path.append((node.state, node.move))
        node = node.parent
    return path[::-1]


def astar(start, goal):
    open_list = []
    heapq.heappush(open_list, PuzzleNode(start, None, None, 0, manhattan_distance(start, goal)))
    closed_set = set()

    while open_list:
        current_node = heapq.heappop(open_list)

        if current_node.state == goal:
            return reconstruct_path(current_node)

        closed_set.add(current_node.state)

        for neighbor, move in get_neighbors(current_node.state):
            if neighbor in closed_set:
                continue

            g = current_node.g + 1
            h = manhattan_distance(neighbor, goal)
            neighbor_node = PuzzleNode(neighbor, current_node, move, g, h)

            heapq.heappush(open_list, neighbor_node)

    return None


def print_puzzle(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()


    start_state = (1, 2, 3,
                   4, 0, 5,
                   6, 7, 8) 

    goal_state = (1, 2, 3,
                  4, 5, 6,
                  7, 8, 0)  

    print("Initial State:")
    print_puzzle(start_state)

    path = astar(start_state, goal_state)

    if path:
        print("Solution found in", len(path) - 1, "moves!\n")
        for step, (state, move) in enumerate(path):
            print("Step", step, ":", "Start" if move is None else move)
            print_puzzle(state)
    else:
        print("No solution found.")

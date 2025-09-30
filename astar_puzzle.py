import heapq

class PuzzleState:
    def __init__(self, board, moves=0, prev=None):
        self.board = board
        self.moves = moves
        self.prev = prev
        self.blank = board.index(0)  # 0 represents the blank tile

    def __lt__(self, other):
        return (self.moves + self.heuristic()) < (other.moves + other.heuristic())

    def heuristic(self):
        """ Manhattan Distance Heuristic """
        distance = 0
        for i, tile in enumerate(self.board):
            if tile == 0:
                continue
            target_x, target_y = divmod(tile - 1, 3)
            current_x, current_y = divmod(i, 3)
            distance += abs(target_x - current_x) + abs(target_y - current_y)
        return distance

    def neighbors(self):
        neighbors = []
        x, y = divmod(self.blank, 3)
        directions = [(-1,0), (1,0), (0,-1), (0,1)]
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < 3 and 0 <= ny < 3:
                new_blank = nx * 3 + ny
                new_board = self.board[:]
                new_board[self.blank], new_board[new_blank] = new_board[new_blank], new_board[self.blank]
                neighbors.append(PuzzleState(new_board, self.moves+1, self))
        return neighbors

def a_star(start, goal):
    pq = []
    heapq.heappush(pq, (0, start))
    visited = set()

    while pq:
        _, state = heapq.heappop(pq)

        if state.board == goal:
            path = []
            while state:
                path.append(state.board)
                state = state.prev
            return path[::-1]

        visited.add(tuple(state.board))

        for neighbor in state.neighbors():
            if tuple(neighbor.board) not in visited:
                heapq.heappush(pq, (neighbor.moves + neighbor.heuristic(), neighbor))
    return None

if __name__ == "__main__":
    start = [1,2,3,4,0,5,6,7,8]   # Initial state
    goal = [1,2,3,4,5,6,7,8,0]    # Goal state

    start_state = PuzzleState(start)
    solution = a_star(start_state, goal)

    if solution:
        print("Solution found in", len(solution)-1, "moves:")
        for step in solution:
            print(step[0:3])
            print(step[3:6])
            print(step[6:9])
            print()
    else:
        print("No solution found")


Added astar_puzzle.py with A* 8-puzzle solver


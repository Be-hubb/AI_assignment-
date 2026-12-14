
import heapq

start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def heuristic(state):

    h = 0

    for i in range(9):
        if state[i] != 0:
            pos = state[i] - 1

            r1, c1 = divmod(i, 3)
            r2, c2 = divmod(pos, 3)

            h += abs(r1-r2) + abs(c1-c2)

    return h


def moves(state):

    result = []
    pos = state.index(0)

    row, col = divmod(pos, 3)

    directions = [(-1,0), (1,0), (0,-1), (0,1)]

    for r, c in directions:

        x = row + r
        y = col + c

        if 0 <= x < 3 and 0 <= y < 3:

            new_pos = x * 3 + y
            temp = list(state)

            temp[pos], temp[new_pos] = temp[new_pos], temp[pos]

            result.append(tuple(temp))

    return result


def solve():

    queue = [(heuristic(start), 0, start)]

    parent = {start: None}
    cost = {start: 0}

    while queue:

        f, g, current = heapq.heappop(queue)

        if g != cost[current]:
            continue

        if current == goal:

            path = []

            while current is not None:
                path.append(current)
                current = parent[current]

            return path[::-1]

        for next_state in moves(current):

            new_cost = g + 1

            if next_state not in cost or new_cost < cost[next_state]:

                cost[next_state] = new_cost
                parent[next_state] = current

                f = new_cost + heuristic(next_state)

                heapq.heappush(queue, (f, new_cost, next_state))

    return None


path = solve()

if path:

    print("Solution found")
    print("Total moves:", len(path)-1)

    for state in path:
        for i in range(0, 9, 3):
            print(state[i:i+3])
        print()

else:
    print("No solution")


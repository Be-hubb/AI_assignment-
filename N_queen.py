
def safe(board, row, col, n):

    for i in range(row):
        if board[i][col] == 1:
            return False

    i = row - 1
    j = col - 1

    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    i = row - 1
    j = col + 1

    while i >= 0 and j < n:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1

    return True


def solve(board, row, n):

    if row == n:
        for i in range(n):
            print(board[i])
        print()
        return 1

    count = 0

    for col in range(n):
        if safe(board, row, col, n):
            board[row][col] = 1

            count += solve(board, row + 1, n)

            board[row][col] = 0

    return count


n = int(input("Enter N: "))

board = [[0 for j in range(n)] for i in range(n)]

result = solve(board, 0, n)

print("Total solutions:", result)



board = [" " for i in range(9)]

def display():
    print(board[0], "|", board[1], "|", board[2])
    print("---------")
    print(board[3], "|", board[4], "|", board[5])
    print("---------")
    print(board[6], "|", board[7], "|", board[8])


def check(p):
    win = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]

    for a, b, c in win:
        if board[a] == board[b] == board[c] == p:
            return True

    return False


def minimax(player):

    if check("O"):
        return 1

    if check("X"):
        return -1

    if " " not in board:
        return 0

    if player == "O":
        best = -100

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax("X")
                board[i] = " "
                best = max(best, score)

        return best

    else:
        best = 100

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax("O")
                board[i] = " "
                best = min(best, score)

        return best


def computer():

    best = -100
    move = -1

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax("X")
            board[i] = " "

            if score > best:
                best = score
                move = i

    if move != -1:
        board[move] = "O"


while True:

    display()

    pos = int(input("Enter position (1-9): ")) - 1

    if pos < 0 or pos > 8 or board[pos] != " ":
        print("Invalid position")
        continue

    board[pos] = "X"

    if check("X"):
        display()
        print("You win!")
        break

    if " " not in board:
        display()
        print("Draw!")
        break

    computer()

    if check("O"):
        display()
        print("Computer wins!")
        break

    if " " not in board:
        display()
        print("Draw!")
        break


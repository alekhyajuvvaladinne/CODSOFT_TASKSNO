import math

board = [" " for _ in range(9)]

wins = [
    [0, 1, 2],
    [3, 4, 5],
    [6, 7, 8],
    [0, 3, 6],
    [1, 4, 7],
    [2, 5, 8],
    [0, 4, 8],
    [2, 4, 6]
]


def display():
    print(board[0], "|", board[1], "|", board[2])
    print("---------")
    print(board[3], "|", board[4], "|", board[5])
    print("---------")
    print(board[6], "|", board[7], "|", board[8])


def winner():
    for a, b, c in wins:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]

    if " " not in board:
        return "Draw"

    return None


# AI decision using Minimax
def minimax(ai):
    result = winner()

    if result == "O":
        return 1
    if result == "X":
        return -1
    if result == "Draw":
        return 0

    if ai:
        best = -math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(False)
                board[i] = " "
                best = max(best, score)

        return best

    else:
        best = math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(True)
                board[i] = " "
                best = min(best, score)

        return best


# AI makes its move
def ai_move():
    best_score = -math.inf
    move = 0

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False)
            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    board[move] = "O"


# Game
while True:

    display()

    # HUMAN MOVE
    choice = int(input("Human (X), choose position 1-9: "))

    if choice < 1 or choice > 9:
        print("Choose between 1 and 9.")
        continue

    if board[choice - 1] != " ":
        print("Position already occupied.")
        continue

    board[choice - 1] = "X"

    result = winner()

    if result:
        display()

        if result == "X":
            print("Human wins!")
        else:
            print("It's a draw!")

        break

    # AI MOVE
    ai_move()
    print("AI (O) has made its move.")

    result = winner()

    if result:
        display()

        if result == "O":
            print("AI wins!")
        else:
            print("It's a draw!")

        break
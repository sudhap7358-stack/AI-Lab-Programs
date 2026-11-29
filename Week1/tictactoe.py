
# Tic-Tac-Toe using Basic Game Logic

board = [" " for i in range(9)]

def display():
    print()
    for i in range(0, 9, 3):
        print(board[i], "|", board[i+1], "|", board[i+2])
        if i < 6:
            print("--+---+--")
    print()

def check_winner(player):
    win = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]

    for a, b, c in win:
        if board[a] == board[b] == board[c] == player:
            return True
    return False

def computer_move():
    # Check if computer can win
    for i in range(9):
        if board[i] == " ":
            board[i] = "X"
            if check_winner("X"):
                return
            board[i] = " "

    # Block human from winning
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            if check_winner("O"):
                board[i] = "X"
                return
            board[i] = " "

    # Choose centre
    if board[4] == " ":
        board[4] = "X"
        return

    # Choose a corner
    for i in [0, 2, 6, 8]:
        if board[i] == " ":
            board[i] = "X"
            return

    # Choose any remaining position
    for i in range(9):
        if board[i] == " ":
            board[i] = "X"
            return

def play():
    print("TIC-TAC-TOE GAME")
    print("Human: O | Computer: X")
    print("Enter position from 1 to 9")

    while True:
        display()

        try:
            pos = int(input("Enter your move: ")) - 1
        except ValueError:
            print("Enter a valid number.")
            continue

        if pos < 0 or pos > 8 or board[pos] != " ":
            print("Invalid move! Try again.")
            continue

        board[pos] = "O"

        if check_winner("O"):
            display()
            print("Human Wins!")
            break

        if " " not in board:
            display()
            print("Game Draw!")
            break

        computer_move()

        if check_winner("X"):
            display()
            print("Computer Wins!")
            break

        if " " not in board:
            display()
            print("Game Draw!")
            break

play()

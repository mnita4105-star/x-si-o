
board = [" ", " ", " ",
         " ", " ", " ",
         " ", " ", " "]

current_player = "X"

while True:

    print("\n")
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])

    print("Player", current_player, "turn")

    position = int(input("Choose a position (1-9): "))

    if position < 1 or position > 9:

        print("Invalid position! Try again.")

    elif board[position - 1] != " ":

        print("Position already occupied!")

    else:

        board[position - 1] = current_player

        if (board[0] == current_player and
            board[1] == current_player and
            board[2] == current_player):

            print("Player", current_player, "WINS!")
            break

        elif (board[3] == current_player and
              board[4] == current_player and
              board[5] == current_player):

            print("Player", current_player, "WINS!")
            break

        elif (board[6] == current_player and
              board[7] == current_player and
              board[8] == current_player):

            print("Player", current_player, "WINS!")
            break

        elif (board[0] == current_player and
              board[3] == current_player and
              board[6] == current_player):

            print("Player", current_player, "WINS!")
            break

        elif (board[1] == current_player and
              board[4] == current_player and
              board[7] == current_player):

            print("Player", current_player, "WINS!")
            break

        elif (board[2] == current_player and
              board[5] == current_player and
              board[8] == current_player):

            print("Player", current_player, "WINS!")
            break

        elif (board[0] == current_player and
              board[4] == current_player and
              board[8] == current_player):

            print("Player", current_player, "WINS!")
            break

        elif (board[2] == current_player and
              board[4] == current_player and
              board[6] == current_player):

            print("Player", current_player, "WINS!")
            break

        # Check draw

        elif " " not in board:

            print("It's a draw!")
            break

        # Change player

        if current_player == "X":

            current_player = "O"

        else:

            current_player = "X"

print("Game over!")

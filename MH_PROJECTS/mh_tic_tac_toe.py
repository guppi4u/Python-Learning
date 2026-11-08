"""
Write a program to create a classic Tic Tac Toe game. Two players take turns
marking Xs and Os on a 3x3 grid. The first player to align three of their marks
either vertically, horizontally, or diagonally wins the game.
The board is printed after each move, with colored marks to distinguish between
the players. The game checks for a winner after each move and ends when a
player wins or when the board is full, resulting in a draw.
"""
"""
ALGO
1. Have a empty list of 9 placeholders 
2. Capture what are winning combinations in tic tac toe game(Stright row , col and diagonal)
3. print board layout 
4. ask user to enter input 
5. check if user input is valid digit 
6. check if cell is empty before user select it for marking 
7. check if cell no is between 0 to 8
8. if any user symbol marking matches with the winning lines combination 
9. declare that user as winner

"""

# 1. Setup: variables are created before anything uses them
board_b = [" "] * 9
winning_lines = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8],   # rows
    [0, 3, 6], [1, 4, 7], [2, 5, 8],   # columns
    [0, 4, 8], [2, 4, 6]               # diagonals
]
player_symbol = "X"
game_over = False

# 2. Function definition: Python only stores this, it runs when called


def print_board():
    for row in range(3):
        start = row * 3
        print(board_b[start], "|", board_b[start + 1], "|", board_b[start + 2])
        if row < 2:
            print("---+---+---")
    print()


# 3. Main game loop: runs once per turn until game_over becomes True
while not game_over:
    # 3a. Show the board and whose turn it is
    print_board()
    print("Player", player_symbol, "turn")

    # 3b. Get a valid move from the player
    while True:
        move = input("Choose a position (0-8): ")
        if not move.isdigit():
            print("Please enter a number.")
            continue
        index = int(move)
        if not (0 <= index <= 8):
            print("Number must be between 0 and 8.")
            continue
        if board_b[index] != " ":
            print("That cell is already taken.")
            continue
        board_b[index] = player_symbol
        break

    # 3c. Check for a win
    game_won = False
    for line in winning_lines:
        if board_b[line[0]] == board_b[line[1]] == board_b[line[2]] != " ":
            print("Winner:", board_b[line[0]])
            game_won = True

    if game_won:
        print_board()
        game_over = True
        continue

    # 3d. Check for a draw (only reached if nobody won)
    if " " not in board_b:
        print_board()
        print("It's a draw!")
        game_over = True
        continue

    # 3e. Switch to the other player for the next turn
    if player_symbol == "X":
        player_symbol = "O"
    else:
        player_symbol = "X"

# 4. Final message: runs once after the loop ends
print("Game over. Thanks for playing!")

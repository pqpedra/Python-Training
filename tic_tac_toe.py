"Tic Tac Toe using Python programming for personal study and practice"
"Simple game to best-practice programming logic and start python from scratch"

# function to create table with 9 spaces
def show_board(board):
    for row in board:
        print(" | ".join(row))    

#function to check if a player has won
def check_winner(board, player):
    #Check Rows
    for i in range(3):
        if board[i][0] == player and board[i][1] == player and board[i][2] == player:
            return True
        
    #Check Columns
    for i in range(3):
        if board[0][i] == player and board[1][i] == player and board[2][i] == player:
            return True
    
    #Check Main Diagonal
    if board[0][0] == player and board[1][1] and board[2][2] == player:
        return True
    
    #Check invert Diagonal
    if board[0][2] == player and board[1][1] and board[2][0] == player:
        return True
    
    return False

# 3x3 board with available spots to be inputed by user
board = [["1","2","3"],["4","5","6"],["7","8","9"]]

#variable to define current player, starting with player X
current_player = "X"

#loop to run the game for 9 rounds (maximum moves)
for round in range(9):
    show_board(board) #to show the board to current player
    choice = input(f"Player {current_player}, choose a position (1-9): ") #wait for user input of board position to play
    pos = int(choice) - 1 #convert input to integer and adjust for 0-indexing
    row, col = pos // 3, pos % 3 #calculate row index

#to confirm if choosen position is available 
    if board[row][col] in ["X", "O"]:
        print("Position already taken, try again.")
        continue

    board[row][col] = current_player #place the current player's mark on the board

    if check_winner(board, current_player):
        show_board(board)
        print(f"Player {current_player} won!")
        break

    if current_player == "X":
        current_player = "O"
    else:
        current_player = "X"

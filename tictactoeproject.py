board = ["-","-","-","-","-","-","-","-","-"]
def print_Board(board):
    print("Here is the state of the board:")
    print(f"{board[0]} {board[1]} {board[2]}")
    print(f"{board[3]} {board[4]} {board[5]}")
    print(f"{board[6]} {board[7]} {board[8]}") 
current_player = "X"
playerNumber = 1

def checkWinner(board, current_player):
    if current_player == board[0] and current_player == board[1] and current_player == board[2]:
        return True 
    if current_player == board[3] and current_player == board[4] and current_player == board[5]:
        return True
    if current_player == board[6] and current_player == board[7] and current_player == board[8]:
        return True
    if current_player == board[0] and current_player == board[4] and current_player == board[8]:
        return True 
    if current_player == board[2] and current_player == board[4] and current_player == board[6]:
        return True
    if current_player == board[0] and current_player == board[3] and current_player == board[6]:
        return True
    if current_player == board[1] and current_player == board[4] and current_player == board[7]:
        return True 
    if current_player == board[2] and current_player == board[5] and current_player == board[8]:
        return True

    return False
for i in range (9):
    print(f"Player {playerNumber}, enter the number representing the location to place your {current_player} (1-9): ")
    location = int(input())  
    while board [location -1]!= "-" or (location >9) or (location < 1):
        print("Invalid move! Keep Trying!")
        location = int(input())
    board[location -1] = current_player 
    print_Board(board)
    if checkWinner(board, current_player):
        print(f"Player {playerNumber} wins!")
        break
    print()

    if current_player == "X": 
        playerNumber = 2
        current_player = "O"
    else: 
        current_player = "X"
        playerNumber = 1

if not checkWinner(board, "X") and not checkWinner(board, "O"):
    print("Tied game!")

   


    

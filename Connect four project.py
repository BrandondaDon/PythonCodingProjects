board = [["-"] * 7 for i in range(6)]

def display_board():
    for i in range(6):
        for j in range(7):
            print(board[i][j], end = " ")
        print()
        
# display_board()
def main():
    print("Welcome To Connect Four!")
    print("------------------------")
    display_board()
    current_Player = "x"
    while True:
        players_turn(current_Player)
        display_board()
        if check_winner():
            print("You've got connect 4!")
            return True
        # display_board()
    
        if current_Player == "x":
            current_Player = "o"
        else:
            current_Player = "x"
            
def players_turn(current_Player):
    valid = False
    while valid != True:
        position = int(input("Place marker in any column on the board. (1-7)"))-1
        if position >=0 and position <= 6:
            valid = True
    for i in range(6):
        row = 5 - i
        if board[row][position] == "-":
            board[row][position] = current_Player
            break
# display_board()

def check_winner():
    for i in range(6):
        row = board[i]
        previous = row[0]
        current_streak = 1
        for j in range(1, 7):
            if previous == row[j]:
                current_streak += 1
            else:
                current_streak = 1
            if current_streak == 4 and row[j] != "-":
                return True
            previous = row[j]    
     
    for i in range(7):       
        previous = board[0][i]
        current_streak = 1
        for j in range(1, 6):                 
            if previous == board[j][i]:
                current_streak += 1              
            else:
                current_streak = 1
            if current_streak == 4 and board[j][i] != "-":
                return True
            previous = board[j][i]

    for i in range(7):       
            
        for j in range(6):
            previous = board[j][i]
            current_streak = 1
            row = j+1
            column = i+1
            while row < 6 and column < 7:                
                if previous == board[row][column]:
                    current_streak += 1              
                else:
                    current_streak = 1
                if current_streak == 4 and board[row][column] != "-":
                    return True
                previous = board[row][column]
                row += 1
                column += 1
            previous = board[j][i]
            current_streak = 1
            row = j+1
            column = i-1
            while row < 6 and column >= 0:                
                if previous == board[row][column]:
                    current_streak += 1              
                else:
                    current_streak = 1
                if current_streak == 4 and board[row][column] != "-":
                    return True
                previous = board[row][column]
                row += 1
                column -= 1     
                    
main()



#place marker
#get the user to tell you were to place marker
#based on whats already on the board you have to figure out where you can put it    
# check for winner

        
        












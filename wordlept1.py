from wordle_helpers import select_random_word, print_color

def print_menu():
    print("Let's Play wordle!")
    print("Type a 5 letter word then hit enter!")

# Do not change this function name!
def main():
    wordle = select_random_word().lower()
    print_menu()
    for i in range(6):
        guess = input("Enter a guess:").lower()
       
        for j in range(5):
            if guess[j] == wordle[j]:
                print_color(guess[j], "GREEN")
        
            elif guess[j] in wordle:
                print_color(guess[j], "YELLOW")
            else:
                print_color(guess[j], "BLACK") 
        print()
        if wordle == guess:
            print("Correct Answer!")
            break
    if guess != wordle:
        print(f"Sorry the word was {wordle}")

    
            









main()
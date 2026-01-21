import random

def print_menu():
    print("Welcome to BlackJack.")
    print("---------------------")
    print("In this game you will be trying to beat the dealer by getting the closet number to 21 or 21.")
    print("The dealer must hit until it reaches 17 or greater then the dealer must stand.")
    print("You can hit as long as you have less than 21, but if you or the dealer go over 21 it is a bust.")
    print("-----------------------------------------------------------------------------------------------------")

balance = 15000






#card_Deck = ['2', '3', '4', '5', '6', '7',
#        '8', '9', '10', 'J', 'Q',
#        'K', 'A'] * 4


suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
values = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
card_Deck = []
for suit in suits:
    for value in values:
        card_Deck.append((suit,value))
#print(card_Deck)

#card_Value = {
#    '2': 2, '3': 3, '4': 4, '5': 5,
#    '6': 6, '7': 7, '8': 8, '9': 9,
#    '10': 10, 'J': 10, 'Q': 10,
#    'K': 10, 'A': 11
#}

def calculate_total(hand):
    total = 0
    aces = 0
    for i in range (len(hand)):
        card = hand[i]
        # total += card[1]
        if card[1] in ['J','Q','K']:
            total += 10

        elif card[1] == 'A':
#            if i > 1:
#                total += 1
#            else:
#                total += 11
            aces += 1
            total += 11
        else:
            total += int(card[1])

    while total > 21 and aces > 0:
        total -= 10
        aces -= 1

    #print(total, "total", hand)
    return total

def bust(hand):
    total = calculate_total(hand)

    if total > 21:
        return True
    else:
        return False

def shuffle_Deck(card_Deck):
    random.shuffle(card_Deck)

players = ['Player 1', 'Dealer']

def players_turn(hand, card_Deck):
    print(hand)
    player_stood = False


    while player_stood == False:
        decision = input("Do you want to Hit or Stand? ").lower()
        if decision == "hit":
            hand.append(card_Deck.pop())
            print(f"Player 1 hand: {hand}")
        else:
            print("Player 1 stands")
            player_stood = True
        hand_total = calculate_total(hand)
        if 'A' in hand[1] and (hand_total >= 11 and hand_total <= 21):
            print(str(hand_total - 10) + "/" + str(hand_total))
        else:
            print(hand_total)
        if bust(hand) == True:
            print("Player 1 busted!")
            break

    if bust(hand):
        return True, player_stood
    else:
        return False, player_stood




    # total = 0
    # for card in hand:
    #     total += card_Value[card]
    # if total > 21:
    #     return True
    # else:
    #     return False

def dealer_turn(hand, p_hand, card_Deck):
    print(f"Dealer hand: {hand}")
    if not bust(p_hand):
        if calculate_total(hand) < 17:
            hand.append(card_Deck.pop())
            print("Dealer hits.")
            print(f"Dealer's hand: {hand}")
            print(calculate_total(hand))
            return False, False


    if bust(hand):
        print("Dealer has busts!")
        return True, False

    print("Dealer stands.")

    return False, True



print_menu()
hide_card = True

def playhand(bet):
    global balance
    shuffle_Deck(card_Deck)

    player_hand = []
    dealer_hand = []
    player_hand.append(card_Deck.pop())
    dealer_hand.append(card_Deck.pop())
    player_hand.append(card_Deck.pop())
    dealer_hand.append(card_Deck.pop())
    player_stood = False
    dealer_stood = False

    print(f"Player hand: {player_hand}")
    if hide_card == True:
        print(f"Dealer hand: HIDDEN {dealer_hand[1]}")


    while not (player_stood and dealer_stood):
        if not player_stood:
            game_over, player_stood = players_turn(player_hand, card_Deck)
            if game_over:
                break
        if not dealer_stood:
            game_over, dealer_stood = dealer_turn(dealer_hand, player_hand, card_Deck)
            if game_over:
                break


    player_total = calculate_total(player_hand)
    dealer_total = calculate_total(dealer_hand)
    if player_total > 21:
        print("Dealer Wins!")
        balance -= bet
    elif dealer_total > 21:
        print("Player Wins!")
        balance += bet
    elif player_total == dealer_total:
        print("Tie Game")
    elif player_total == 21 or player_total > dealer_total:
        print("Player Wins!")
        balance += bet
    elif dealer_total == 21 or dealer_total > player_total:
        print("Dealer Wins!")
        balance -= bet

while balance > 0:
    bet = int(input("How much would you like to bet?"))
    if bet > 500:
        print("Invalid bet")
    elif bet == 0:
        print("Player must bet!")
    else:
        playhand(bet)
        print(f"Your balance is now:{balance}")














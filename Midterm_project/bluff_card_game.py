import random



print('Lets play card game BLUFF!!')
print('If you dont know how to play then search on google and come back to play :)')
# Create a full deck of 52 cards (only ranks, no suits for simplicity)
ranks = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
deck = ranks * 4  
    # 4 of each rank = 52 cards
    

    # Shuffle the deck
random.shuffle(deck)
    

    # Deal 7 cards to user and computer
user_hand = deck[:7]
computer_hand = deck[7:14]    

print("Your hand:", user_hand)

    # USER'S TURN
user_card = input("Pick one card from your hand to play: ")
user_claim = input("What card do you say it is? (e.g. A, 2, 3): ")

    # Computer randomly decides to call bluff or not
call_bluff = random.choice(['yes', 'no'])

if call_bluff == 'yes':
    print("Computer says: 'I think you're bluffing!'")
    if user_card != user_claim:
          print("You were bluffing! You pick up the pile.")
    else:
          print("You were honest! Computer picks up the pile.")
else:
         print("Computer does not call bluff.")

    # COMPUTER'S TURN
computer_card = random.choice(computer_hand)
computer_is_lying = random.choice([True, False])

if computer_is_lying:
    computer_claim = random.choice(ranks)
       #Checking if same card was randomly picked for bluffing by computer
    if computer_card == computer_claim:
           computer_is_lying = False
else:
       computer_claim = computer_card

print("\nComputer plays a card and says it's:", computer_claim)

    # USER DECIDES TO CALL BLUFF
user_call = input("Do you want to call bluff? (yes/no): ")

if user_call == 'yes':
    if computer_is_lying:
          print("You caught the computer bluffing! It picks up the pile.")
    else:
          print("Computer was honest! You pick up the pile.")
else:
          print("You did not call bluff.")

print("\nGame over! Just one round :)")
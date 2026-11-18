#Midterm project combining all the concepts learned in class so far

choice = int(input("HEYY! Welcome to my midterm project! Please choose a number to indicate your mood peference:" \
"\n1. I want to watch people draw something 🥳\n2. I want to buy something 🤪\n3. I want to play something 🤙\n4. I want to challenge myself 😎\n5. I want to learn something 🥸\n"))

if choice < 1 or choice > 5:
    print("Please enter a valid number between 1 and 5")

if choice == 1:
    drawing_choice = int(input("Please choose a number to indicate what you want to watch being drawn:" \
    "\n1. A dragon 🐉\n2. A tree 🌳\n3. A car 🚗\n")) 
    if drawing_choice ==1:
        import dragon_drawing
    elif drawing_choice ==2:
        import tree_drawing
    elif drawing_choice ==3:
        import car_drawing

elif choice == 2:
    buying_choice = int(input("Please choose a number to indicate what you want to buy:" \
    "\n1. A sports car 🏎️\n2. A house 🏠\n"))
    if buying_choice ==1:
        print("Ok...directing you to the sports car store...")
        import car_store
    elif buying_choice ==2:
        print("Ok...directing you to the house store...")
        import house_store

elif choice == 3:
    playing_choice = int(input("Please choose a number to indicate what you want to play:"
    "\n1. Hangman \n2. Top Trumps 3. Card Game BLUFF\n"))
    if playing_choice ==1:
        import hangman
    elif playing_choice ==2:
        import top_trumps
    elif playing_choice ==3:
        import bluff_card_game

elif choice == 4:
    challenge_choice = int(input("Please choose a number to indicate what you want to challenge yourself with:"
    "\n1. Joining an elite club \n2. Math puzzles \n3. Riddles\n"))
    if challenge_choice ==1:
        import elite_club_joining
    elif challenge_choice ==2:
        import math_puzzles
    elif challenge_choice ==3:
        import riddles

elif choice == 5:
    learning_choice = int(input("Please choose a number to indicate what you want to learn:"
    "\n1. Learn about F1 \n2. Learn about animals \n"))
    if learning_choice ==1:
        import f1_learning
    elif learning_choice ==2:
        import animal_learning
   
    
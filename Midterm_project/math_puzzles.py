import random
#Create a dictionary of math puzzles and their answers
puzzles = {
    "What is the next number in the sequence: 2, 4, 8, 16, ?": "32",
    "A fruit basket contains 10 fruits in total, consisting only of apples and oranges. There are two more apples than oranges in the basket.How many apples are in the basket?": "6 apples",
    "If a train travels at a speed of 60 miles per hour, how long will it take to travel 180 miles?": "3 hours",
    "A rectangle has a length of 10 units and a width of 5 units. What is the area of the rectangle?": "50 square units",
    "If a car travels 240 miles in 4 hours, what is its average speed in miles per hour?": "60 mph",
    "A pizza is divided into 8 equal slices. If you eat 3 slices, what fraction of the pizza have you eaten?": "3/8"
}

#Picking a random puzzle from the dictionary and checking the answer
puzzle, answer = random.choice(list(puzzles.items()))
print("Math Puzzle: ", puzzle)
user_answer = input("Your answer: ")
if user_answer.strip().lower() == answer.lower():
    print("Correct! Well done.")
else:
    print("Incorrect. The correct answer is: ", answer)
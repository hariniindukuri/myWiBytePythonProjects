#Create a dictionary of riddles and their answers
riddles = {
    "I speak without a mouth and hear without ears. I have no body, but I come alive with wind. What am I?": "echo",
    "I come from a mine and get surrounded by wood always. Everyone uses me. What am I?": "pencil lead",
    "I have keys but no locks. I have space but no room. You can enter, but you can't go outside. What am I?": "keyboard",
    "I am not alive, but I grow; I don't have lungs, but I need air; I don't have a mouth, but water kills me. What am I?": "fire",
    "I am always hungry and will die if not fed, but if you give me water, I will die. What am I?": "fire"
}

#Picking a random riddle from the dictionary and checking the answer
import random
riddle, answer = random.choice(list(riddles.items()))
print("Riddle: ", riddle)
user_answer = input("Your answer: ")
if user_answer.strip().lower() == answer.lower():
    print("Correct! Well done.")
else:
    print("Incorrect. The correct answer is: ", answer)
import tkinter as tk
import random
from tkinter import messagebox

# Basic setup
window = tk.Tk()
window.title("Wordle")
window.geometry("350x500")
window.config(bg='black')

# Load words
with open('Five_letterwords_new.txt') as f:
    wordlist = f.read().split('\n')

chosenWord = random.choice(wordlist)
guessnum = 0
max_guesses = 6
win = False
score = 0
letter_buttons = []

# Widgets
EntryBox = tk.Entry(bg='gray20', fg='white', insertbackground='white')
EntryBox.grid(row=99, column=0, columnspan=5, pady=5)

# Functions
def reset_game():
    global chosenWord, guessnum, win
    chosenWord = random.choice(wordlist)
    guessnum = 0
    win = False
    EntryBox.delete(0, tk.END)
    for widget in window.grid_slaves():
        info = widget.grid_info()
        if int(info["row"]) < 99:
            widget.destroy()
    for btn in letter_buttons:
        btn.config(bg='gray30')

def show_hint():
    hint = f"First letter: {chosenWord[0].upper()}\nVowels: {sum(c in 'aeiou' for c in chosenWord)}"
    messagebox.showinfo("Hint", hint)

def press_letter(letter):
    current = EntryBox.get()
    if len(current) < 5:
        EntryBox.insert(tk.END, letter)

def backspace():
    current = EntryBox.get()
    EntryBox.delete(0, tk.END)
    EntryBox.insert(0, current[:-1])

def getWord():
    global guessnum, win, score
    if win or guessnum >= max_guesses:
        return

    guessedWord = EntryBox.get().lower()
    if guessedWord not in wordlist:
        messagebox.showinfo("Invalid", "Word not in list")
        return

    cnt = 0
    for i in range(5):
        lbl = tk.Label(text=guessedWord[i].upper(), font=12, width=4, relief='solid', borderwidth=1, 
                       bg='black', fg='white')
        lbl.grid(row=guessnum, column=i)

        if guessedWord[i] == chosenWord[i]:
            lbl.config(bg='green')
            update_keyboard_color(guessedWord[i], 'green')
        elif guessedWord[i] in chosenWord:
            if cnt < guessedWord.count(guessedWord[i]) - chosenWord.count(guessedWord[i]):
                lbl.config(bg='grey')
                update_keyboard_color(guessedWord[i], 'grey')
                cnt += 1
            else:
                lbl.config(bg='gold')
                update_keyboard_color(guessedWord[i], 'gold')
        else:
            lbl.config(bg='grey')
            update_keyboard_color(guessedWord[i], 'grey')

    if guessedWord == chosenWord:
        win = True
        score += 1
        messagebox.showinfo("Congrats!", f"You guessed it! Score: {score}")
    elif guessnum == max_guesses - 1:
        messagebox.showinfo("Game Over", f"The word was: {chosenWord.upper()}")

    guessnum += 1
    EntryBox.delete(0, tk.END)

def update_keyboard_color(letter, color):
    for btn in letter_buttons:
        if btn['text'].lower() == letter:
            current_color = btn.cget('bg')
            priority = {'green': 3, 'gold': 2, 'grey': 1, 'gray30': 0}
            if priority[color] > priority.get(current_color, 0):
                btn.config(bg=color)

def create_keyboard():
    global letter_buttons
    letters = "QWERTYUIOPASDFGHJKLZXCVBNM"
    row_base = 101
    row = 0
    col = 0
    for i, letter in enumerate(letters):
        btn = tk.Button(text=letter, width=3, command=lambda l=letter: press_letter(l), bg='gray30', fg='white')
        btn.grid(row=row_base + row, column=col, padx=1, pady=1)
        letter_buttons.append(btn)
        col += 1
        if (i + 1) in [10, 19]:
            row += 1
            col = 0

    # Add backspace button
    back_btn = tk.Button(text='<', width=3, command=backspace, bg='gray30', fg='white')
    back_btn.grid(row=row_base + 2, column=col, padx=1, pady=1)
    letter_buttons.append(back_btn)

# Buttons
GuessButton = tk.Button(text="Guess", command=getWord, bg='gray30', fg='white')
GuessButton.grid(row=100, column=0, columnspan=2, pady=5)

HintButton = tk.Button(text="Hint", command=show_hint, bg='gray30', fg='white')
HintButton.grid(row=100, column=2, columnspan=1, pady=5)

ResetButton = tk.Button(text="Play Again", command=reset_game, bg='gray30', fg='white')
ResetButton.grid(row=100, column=3, columnspan=2, pady=5)

# Key bindings
window.bind('<Return>', lambda e: getWord())

create_keyboard()
window.mainloop()

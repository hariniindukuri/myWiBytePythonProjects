
import turtle
import random

# Connect 4 Game

screen = turtle.Screen()
screen.setup(800, 700)
screen.setworldcoordinates(-500, -500, 500, 500)
screen.title("Connect 4")
screen.bgcolor("white")
screen.tracer(0, 0)

# Choosing colours

colours = ["red", "blue", "green", "purple",
           "orange", "pink", "brown", "black"]

player_colour = screen.textinput(
    "Choose Colour",
    "Enter your colour: red, blue, green, purple, orange, pink, brown or black"
)

if player_colour == None:
    player_colour = "red"

player_colour = player_colour.lower()

if player_colour not in colours:
    player_colour = "red"

computer_colours = []

for colour in colours:
    if colour != player_colour:
        computer_colours.append(colour)

computer_colour = random.choice(computer_colours)

# Turtle setup

t = turtle.Turtle()
t.speed(0)
t.hideturtle()
t.up()

words = turtle.Turtle()
words.hideturtle()
words.up()

# Board

rows = 6
cols = 7

board = []

for i in range(rows):
    row = []
    for j in range(cols):
        row.append(0)
    board.append(row)

turn = 1
game_over = False


# Draw the blue rectangle

def draw_rectangle():

    t.goto(-350, -100)
    t.fillcolor("skyblue")
    t.down()
    t.begin_fill()

    t.goto(-350, 500)
    t.goto(350, 500)
    t.goto(350, -100)
    t.goto(-350, -100)

    t.end_fill()
    t.up()


# Draw circles

def draw_circle(x, y, colour):

    t.goto(x, y - 40)
    t.setheading(0)
    t.fillcolor(colour)
    t.down()
    t.begin_fill()
    t.circle(40)
    t.end_fill()
    t.up()


# Draw the board

def draw_board():

    t.clear()
    draw_rectangle()

    for i in range(rows):
        for j in range(cols):

            x = -300 + j * 100
            y = 450 - i * 100

            if board[i][j] == 0:
                draw_circle(x, y, "white")

            elif board[i][j] == 1:
                draw_circle(x, y, player_colour)

            else:
                draw_circle(x, y, computer_colour)

    screen.update()


# Display whose turn it is

def show_turn(message):

    words.clear()
    words.goto(0, -180)
    words.color("black")
    words.write(message, align="center",
                font=("Arial", 20, "bold"))

    screen.update()


# Find the lowest empty row

def lowest_row(col):

    for i in range(rows - 1, -1, -1):

        if board[i][col] == 0:
            return i

    return -1


# Find columns which are not full

def open_columns():

    available = []

    for j in range(cols):

        if lowest_row(j) != -1:
            available.append(j)

    return available


# Check if someone has won

def check_winner(player):

    # Horizontal check

    for i in range(rows):
        for j in range(cols - 3):

            win = True

            for k in range(4):
                if board[i][j+k] != player:
                    win = False

            if win:
                cells = []
                for k in range(4):
                    cells.append((i, j+k))
                return cells

    # Vertical check

    for i in range(rows - 3):
        for j in range(cols):

            win = True

            for k in range(4):
                if board[i+k][j] != player:
                    win = False

            if win:
                cells = []
                for k in range(4):
                    cells.append((i+k, j))
                return cells

    # Diagonal upwards

    for i in range(3, rows):
        for j in range(cols - 3):

            win = True

            for k in range(4):
                if board[i-k][j+k] != player:
                    win = False

            if win:
                cells = []
                for k in range(4):
                    cells.append((i-k, j+k))
                return cells

    # Diagonal downwards

    for i in range(rows - 3):
        for j in range(cols - 3):

            win = True

            for k in range(4):
                if board[i+k][j+k] != player:
                    win = False

            if win:
                cells = []
                for k in range(4):
                    cells.append((i+k, j+k))
                return cells

    return None


# Winning animation

def flash(cells, player, times):

    if times == 0:
        draw_board()
        return

    draw_board()

    if times % 2 == 0:
        colour = "gold"
    elif player == 1:
        colour = player_colour
    else:
        colour = computer_colour

    for cell in cells:

        i = cell[0]
        j = cell[1]

        x = -300 + j * 100
        y = 450 - i * 100

        draw_circle(x, y, colour)

    screen.update()

    # Repeat animation after 350 milliseconds

    screen.ontimer(
        lambda: flash(cells, player, times - 1),
        350
    )


# End the game

def end_game(player):

    global game_over

    game_over = True

    cells = check_winner(player)

    if player == 1:
        show_turn("PLAYER WINS!")
    else:
        show_turn("COMPUTER WINS!")

    flash(cells, player, 8)


# Check if the board is full

def check_draw():

    if len(open_columns()) == 0:
        return True

    return False


# Computer's turn

def computer_turn():

    global turn, game_over

    if game_over:
        return

    available = open_columns()

    if len(available) == 0:
        return

    col = random.choice(available)
    row = lowest_row(col)

    board[row][col] = 2

    draw_board()

    if check_winner(2) != None:
        end_game(2)

    elif check_draw():
        game_over = True
        show_turn("GAME DRAW!")

    else:
        turn = 1
        show_turn("Your Turn (" + player_colour.upper() + ")")


# Player's turn

def play(x, y):

    global turn, game_over

    if game_over or turn != 1:
        return

    col = int((x + 350) // 100)

    if col < 0 or col >= cols:
        return

    row = lowest_row(col)

    if row == -1:
        return

    board[row][col] = 1

    draw_board()

    if check_winner(1) != None:
        end_game(1)
        return

    if check_draw():
        game_over = True
        show_turn("GAME DRAW!")
        return

    turn = 2

    show_turn("Computer's Turn (" + computer_colour.upper() + ")")

    # Computer waits for 2 seconds

    screen.ontimer(computer_turn, 2000)


# Start game

draw_board()

show_turn("Your Turn (" + player_colour.upper() + ")")

screen.onclick(play)

turtle.mainloop()

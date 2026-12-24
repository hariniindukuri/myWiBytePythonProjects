
import turtle
import math
import time

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

ts = turtle.Screen()
ts.title('BIT BY BIT - Binary Wave Machine')
ts.bgcolor('black')
ts.setup(900, 650)
ts.tracer(0)

# LED settings
cols = 32
rows = 20
size = 15

start_x = -240
start_y = -150

# LED array
leds = []

for i in range(cols):
    leds.append(i)

# Draw one LED
def draw_sq(x, y, clr):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.fillcolor(clr)
    t.pencolor(clr)
    t.pendown()
    t.begin_fill()

    for i in range(4):
        t.forward(size - 1)
        t.left(90)

    t.end_fill()
    t.penup()


# Label the LEDs
label = turtle.Turtle()
label.hideturtle()
label.speed(0)
label.color('white')

for i in range(cols):
    label.penup()
    label.goto(start_x + i * size, start_y + rows * size + 12)
    label.write('b' + str(i), font=('Arial', 7, 'normal'))

label.goto(-65, 205)
label.write('BIT BY BIT - WAVE MACHINE',
            font=('Arial', 16, 'bold'))


# Add a wave to the binary patterns
def add_wave(patterns, phase, shift, amp):

    for col in range(cols):

        height = int((rows - 1) / 2 +
                     math.sin(col * 0.35 - phase + shift) * amp)

        if 0 <= height < rows:
            patterns[height] = patterns[height] | (1 << col)

        if 0 <= height - 1 < rows:
            patterns[height - 1] = patterns[height - 1] | (1 << col)


# Select pattern
print('1. Travelling Wave')
print('2. Double Wave')
print('3. Expanding Wave')
print('4. Inverting Wave')

style = int(input('Choose a pattern (1-4): '))

if style < 1 or style > 4:
    style = 1

phase = 0

# 32-bit mask
full = (1 << cols) - 1

while True:

    t.clear()

    # Create empty binary patterns
    cyan = [0] * rows
    pink = [0] * rows

    # PATTERN 1 - TRAVELLING WAVE
    if style == 1:

        add_wave(cyan, phase, 0, 8.5)

    # PATTERN 2 - DOUBLE WAVE
    if style == 2:

        add_wave(cyan, phase, 0, 8.5)
        add_wave(pink, phase, 2, 8.5)

    # PATTERN 3 - EXPANDING WAVE
    if style == 3:

        amp = 2 + (math.sin(phase * 0.5) + 1) * 3.5

        add_wave(cyan, phase, 0, amp)
        add_wave(pink, phase, 2, amp)

    # PATTERN 4 - INVERTING WAVE
    if style == 4:

        add_wave(cyan, phase, 0, 8.5)

        for row in range(rows):
            pink[row] = cyan[row] ^ full

    # DRAW THE LED MATRIX
    for row in range(rows):

        for col in range(cols):

            b1 = (cyan[row] & (1 << col)) >> col
            b2 = (pink[row] & (1 << col)) >> col

            x = start_x + col * size
            y = start_y + row * size

            if b2 == 1:
                draw_sq(x, y, '#FF00FF')

            elif b1 == 1:
                draw_sq(x, y, '#00FFFF')

            else:
                draw_sq(x, y, '#101820')

    ts.update()

    phase = phase + 0.15

    time.sleep(0.04)

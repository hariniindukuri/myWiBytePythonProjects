import turtle

screen = turtle.Screen()
screen.setup(width=900, height=550)
screen.bgcolor("#1A252F")  # Night sky background
screen.title("Advanced Sports Car - Python Turtle")

t = turtle.Turtle()
t.speed(0)  
t.hideturtle()


def draw_polygon(points, fill_color, border_color=None, pen_size=2):
    t.penup()
    t.goto(points[0])
    t.pensize(pen_size)
    t.color(border_color if border_color else fill_color, fill_color)
    t.pendown()
    t.begin_fill()
    for x, y in points[1:]:
        t.goto(x, y)
    t.goto(points[0])
    t.end_fill()


def draw_wheel(x, y, radius):
    # Wheel arch shadow
    t.penup()
    t.setheading(0)
    t.goto(x, y - radius - 6)
    t.color("#111111")
    t.begin_fill()
    t.circle(radius + 6)
    t.end_fill()

    # Outer rubber tire
    t.setheading(0)
    t.goto(x, y - radius)
    t.color("#222222")
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

    # Inner metallic rim
    t.setheading(0)
    t.goto(x, y - radius * 0.65)
    t.color("#BDC3C7")
    t.begin_fill()
    t.circle(radius * 0.65)
    t.end_fill()

   
    t.setheading(0)
    t.goto(x + 8, y - 5)
    t.color("#E74C3C")
    t.begin_fill()
    t.circle(10)
    t.end_fill()

    
    t.pensize(3)
    t.color("#2C3E50")
    for angle in range(0, 360, 72):
        t.penup()
        t.goto(x, y)
        t.setheading(angle)
        t.pendown()
        t.forward(radius * 0.62)

    
    t.penup()
    t.setheading(0)
    t.goto(x, y - 6)
    t.color("#ECF0F1")
    t.begin_fill()
    t.circle(6)
    t.end_fill()


draw_polygon([(-450, -86), (450, -86), (450, -275), (-450, -275)], "#2C3E50")
# Dashed road lines
for x in range(-420, 450, 90):
    draw_polygon([(x, -175), (x + 50, -175), (x + 50, -183), (x, -183)], "#F1C40F")


draw_polygon([(-265, 35), (-290, 75), (-255, 75), (-240, 35)], "#C0392B")
draw_polygon([(-305, 75), (-240, 75), (-245, 85), (-300, 85)], "#E74C3C")


car_body = [
    (-270, -40), (-265, 35), (-180, 45), (-95, 115),
    (55, 115), (155, 50), (265, 30), (280, -15),
    (265, -40)
]
draw_polygon(car_body, "#E74C3C", "#922B21", 2)


draw_polygon([(-255, -40), (255, -40), (245, -25), (-245, -25)], "#1C2833")


rear_window = [(-160, 48), (-90, 103), (-25, 103), (-25, 48)]
draw_polygon(rear_window, "#34495E", "#1C2833", 2)


front_window = [(-12, 48), (-12, 103), (48, 103), (132, 48)]
draw_polygon(front_window, "#5D6D7E", "#1C2833", 2)

draw_polygon([(105, 42), (125, 55), (132, 42)], "#C0392B")


t.penup()
t.goto(-18, 45)
t.color("#922B21")
t.pensize(2)
t.pendown()
t.goto(-18, -22)


draw_polygon([(-65, 25), (-35, 25), (-35, 31), (-65, 31)], "#1C2833")


headlight = [(245, 18), (274, 12), (268, 2), (240, 8)]
draw_polygon(headlight, "#F9E79F", "#F1C40F", 1)


taillight = [(-267, 25), (-245, 25), (-248, 12), (-268, 12)]
draw_polygon(taillight, "#FF5733", "#900C3F", 1)


draw_wheel(-165, -42, 44)
draw_wheel(165, -42, 44)

turtle.done()

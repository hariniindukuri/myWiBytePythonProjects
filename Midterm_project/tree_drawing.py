import turtle
t = turtle.Turtle()

screen = t.screen
screen.tracer(0)

def branch(sz, level):
  if level > 0:

    if level ==1:
       t.color('green')
    else:
        t.color('brown')

    t.pensize(level)
    t.forward(sz)

    if level == 1:
       t.color('red')
       t.dot(5)


    t.right(20)
    branch(0.8*sz, level -1)   
    t.left(2*20)
    branch(0.8*sz, level -1)
    t.right(20)
    t.penup()
    t.forward(-sz)
    t.pendown()

ts = t.screen 
t.penup()
t.goto(0, -150)
t.setheading(90)
t.pendown()
branch(100, 8)
screen.update()
turtle.done()





import turtle

t = turtle.Turtle()
t.hideturtle()

def draw_line(x0, y0, x1, y1):
    t.penup()
    t.goto(x0, y0)
    t.pendown()
    t.goto(x1, y1)


def draw_rectangle(x0, y0, length, htg, clr):
    t.fillcolor(clr)
    t.pencolor(clr)  # Makes the outline the same colour as the square

    t.begin_fill()
    draw_line(x0, y0, x0+length, y0)
    draw_line(x0+length, y0, x0+length, y0+htg)
    draw_line(x0+length, y0+htg, x0, y0+htg)
    draw_line(x0, y0+htg, x0, y0)
    t.end_fill()


ts = turtle.getscreen()
ts.bgcolor("#071426")

n_rows = 36
n_cols = 36
x_val = -300
y_val = 241

ts.tracer(10)

for kk in range(n_rows):

    if kk == 0:
        color_list = [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,3,3,2,1,1,1,1,1,2,4,3,2,1,1,1,1,1,1,1,1]

    elif kk == 1:
        color_list = [1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,3,4,4,4,2,1,1,1,2,4,5,6,3,2,1,1,1,1,1,1,1]

    elif kk == 2:
        color_list = [1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,3,5,5,3,2,1,1,2,4,5,7,6,3,2,1,1,1,1,1,1,1]

    elif kk == 3:
        color_list = [1,1,1,1,1,1,1,1,1,1,1,1,1,2,3,5,5,3,2,1,2,2,4,5,7,6,3,2,1,1,1,1,1,1,1,1]

    elif kk == 4:
        color_list = [1,1,1,1,1,1,1,1,1,1,1,1,1,2,3,5,5,3,2,2,4,4,5,7,7,6,3,2,1,1,1,1,5,1,1,8]

    elif kk == 5:
        color_list = [1,1,1,1,1,1,1,1,1,1,1,1,2,3,5,5,5,4,3,3,5,5,7,7,6,3,2,1,1,1,1,1,1,1,8,1]

    elif kk == 6:
        color_list = [1,1,1,1,1,1,1,1,1,1,1,2,3,5,5,5,5,7,5,5,7,7,7,5,6,3,2,1,1,1,1,7,1,7,8,7]

    elif kk == 7:
        color_list = [1,1,1,1,1,1,1,1,1,1,1,2,3,5,7,7,7,7,7,7,7,7,5,6,3,2,1,1,1,1,8,1,5,9,10,7]

    elif kk == 8:
        color_list = [1,1,1,1,1,1,1,1,1,1,2,4,7,7,7,7,7,7,7,7,7,5,5,6,3,2,1,1,1,1,1,6,7,8,10,7]

    elif kk == 9:
        color_list = [1,1,1,1,1,1,1,1,1,2,4,7,7,7,7,7,7,7,7,7,7,7,5,5,6,3,2,1,1,1,6,7,9,8,10,7]

    elif kk == 10:
        color_list = [1,1,1,1,1,1,1,1,2,4,7,7,7,7,7,7,7,7,7,7,7,7,7,5,5,6,3,2,1,1,1,6,9,8,10,10]

    elif kk == 11:
        color_list = [2,2,1,1,1,1,1,2,4,5,5,4,7,7,7,5,4,4,7,7,7,7,7,5,5,6,3,2,1,1,1,1,5,5,8,10]

    elif kk == 12:
        color_list = [4,4,2,1,1,1,1,2,3,5,5,4,7,7,5,4,2,4,7,7,7,7,7,7,5,5,6,3,2,1,1,1,6,5,8,10]

    elif kk == 13:
        color_list = [5,5,4,2,1,1,1,2,3,4,5,5,4,5,4,2,2,7,7,7,7,7,7,7,5,5,6,3,2,1,1,6,8,9,9,8]

    elif kk == 14:
        color_list = [7,5,3,2,1,1,1,1,2,3,4,5,7,3,11,2,7,7,7,7,7,7,7,5,5,5,5,6,3,2,1,6,8,8,5,9]

    elif kk == 15:
        color_list = [5,4,2,1,1,1,1,1,2,3,5,5,7,7,7,7,7,7,7,7,7,5,5,5,5,5,5,6,3,2,1,1,6,8,5,5]

    elif kk == 16:
        color_list = [5,3,2,1,1,1,2,2,4,5,5,7,7,7,7,7,7,7,7,3,3,4,5,5,5,5,5,6,3,2,1,1,1,6,7,8]

    elif kk == 17:
        color_list = [4,2,1,1,1,2,4,4,7,7,7,7,7,7,7,7,7,7,4,5,5,5,5,5,5,5,5,5,6,3,2,1,1,2,6,5]

    elif kk == 18:
        color_list = [3,2,1,1,2,4,7,7,7,7,7,7,7,7,7,7,4,3,5,5,5,5,5,5,5,5,5,5,6,3,2,1,1,2,4,6]

    elif kk == 19:
        color_list = [3,2,1,1,2,4,7,7,4,7,7,7,7,7,4,4,5,5,5,5,5,5,5,5,5,5,5,5,6,3,2,1,1,2,4,6]

    elif kk == 20:
        color_list = [6,4,2,1,1,2,4,7,6,7,7,7,4,4,5,5,5,5,5,5,4,4,4,5,5,5,5,5,5,6,3,2,1,2,4,5]

    elif kk == 21:
        color_list = [6,3,2,1,1,2,3,7,7,7,7,4,2,3,5,5,5,5,3,3,3,4,5,5,5,5,5,5,5,6,3,2,1,2,4,5]

    elif kk == 22:
        color_list = [6,3,2,1,1,1,2,3,7,7,4,5,3,5,5,4,3,3,2,2,3,4,5,5,5,5,5,5,5,6,3,2,2,4,5,5]

    elif kk == 23:
        color_list = [6,3,2,1,1,1,1,2,3,3,3,5,5,4,3,2,2,2,1,1,2,4,5,5,5,5,5,5,5,5,6,2,4,6,5,5]

    elif kk == 24:
        color_list = [5,6,4,2,1,1,1,1,2,2,2,3,3,3,2,1,1,1,1,1,2,3,5,5,5,5,5,5,5,5,5,3,6,5,5,7]

    elif kk == 25:
        color_list = [5,6,3,2,1,1,1,1,1,1,1,2,2,2,1,1,1,1,1,1,2,3,5,5,5,5,5,5,5,5,5,3,5,5,7,3]

    elif kk == 26:
        color_list = [11,5,4,2,2,2,1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,3,5,5,5,5,5,5,5,5,5,3,5,7,7,3]

    elif kk == 27:
        color_list = [11,5,5,3,3,3,2,2,2,1,1,1,1,1,1,1,1,1,1,1,2,3,5,5,5,5,5,5,5,5,5,4,7,7,3,2]

    elif kk == 28:
        color_list = [11,11,5,5,6,6,3,3,3,2,2,1,1,1,1,1,1,1,1,1,2,3,5,5,5,5,5,5,5,7,7,7,6,3,2,1]

    elif kk == 29:
        color_list = [11,11,11,11,11,5,6,6,6,3,3,2,1,1,1,1,1,1,1,2,2,3,5,5,5,5,5,5,5,7,7,7,6,3,2,2]

    elif kk == 30:
        color_list = [11,11,11,11,11,11,11,11,5,6,6,3,2,1,1,1,1,2,2,4,4,3,5,5,5,5,5,5,7,7,7,7,6,4,2,3]

    elif kk == 31:
        color_list = [11,11,11,11,11,11,11,11,11,11,5,6,4,2,2,2,2,4,4,7,7,4,5,5,5,5,5,5,7,7,7,7,7,3,3,4]

    elif kk == 32:
        color_list = [11,11,11,11,11,11,11,11,11,11,11,5,6,4,3,4,4,7,7,7,3,5,5,5,5,5,5,7,7,7,7,7,7,6,4,5]

    elif kk == 33:
        color_list = [11,11,11,11,11,11,11,11,11,11,11,11,5,6,4,3,3,3,7,7,3,5,5,5,5,5,7,7,7,7,7,7,7,7,6,3]

    elif kk == 34:
        color_list = [11,11,11,11,11,11,11,3,3,11,11,11,11,3,3,6,5,4,3,3,5,5,5,5,5,7,7,7,7,7,7,7,7,7,4,6]

    elif kk == 35:
        color_list = [11,11,11,11,11,11,3,6,6,4,3,3,3,6,5,5,7,7,4,4,5,5,5,7,7,7,7,7,7,7,7,7,7,7,6,5]


    # Small personal changes to the dragon

    if kk == 4:
        color_list[20] = 8
        color_list[21] = 9

    elif kk == 5:
        color_list[21] = 8
        color_list[22] = 9

    elif kk == 6:
        color_list[22] = 8
        color_list[23] = 9

    elif kk == 18:
        color_list[8] = 8
        color_list[12] = 6
        color_list[24] = 8

    elif kk == 19:
        color_list[10] = 8
        color_list[20] = 6
        color_list[26] = 8

    elif kk == 20:
        color_list[9] = 8
        color_list[17] = 8
        color_list[25] = 6

    elif kk == 25:
        color_list[23] = 8
        color_list[27] = 9

    elif kk == 26:
        color_list[24] = 8


    # Draw each square

    for jj in range(len(color_list)):

        if color_list[jj] == 1:
            clr = '#07152F'

        elif color_list[jj] == 2:
            clr = '#EAFBFF'

        elif color_list[jj] == 3:
            clr = '#020817'

        elif color_list[jj] == 4:
            clr = '#102B55'

        elif color_list[jj] == 5:
            clr = '#164B9B'

        elif color_list[jj] == 6:
            clr = '#176BC1'

        elif color_list[jj] == 7:
            clr = '#319CE5'

        elif color_list[jj] == 8:
            clr = '#83D5FF'

        elif color_list[jj] == 9:
            clr = '#B8E9FF'

        elif color_list[jj] == 10:
            clr = '#D6F4FF'

        elif color_list[jj] == 11:
            clr = '#087EBA'

        draw_rectangle(x_val, y_val, 15, 15, clr)
        x_val = x_val + 15

    x_val = -300
    y_val = y_val - 15

turtle.update()
ts.update()
turtle.mainloop()


#CREDITS FOR MAIN IDEA : https://github.com/viyaan0410-eng/wibyte-workspace/blob/main/Lvl1%20P6.py 
import turtle
screen=turtle.Screen()
screen.bgcolor("purple")
screen.title("Neon mandala")
board=turtle.Turtle()
board.speed("fastest")
board.hideturtle()
colors=["pink","blue","yellow","red","orange","green","gold","white"]
for i in range(80):
    board.color(colors[i%len(colors)])
    board.width(2)
    board.forward(i*2)
    board.right(91)
board.penup()
board.goto(0,-60)
board.setheading(90)
board.pendown()
board.color("black","gold")
board.begin_fill()
for i in range(5):
    board.forward(130)
    board.right(144)
board.end_fill()
board.penup()
board.goto(0,0)
board.pendown()
inner_colors=("yellow","black","gold","red","white")
for i in range(36):
    board.color(inner_colors[i%len(inner_colors)],inner_colors[(i+2)%len(inner_colors)])
    board.begin_fill()
    for i in range(4):
        board.forward(55)
        board.right(90)
    board.end_fill()
    board.right(10)
    
turtle.done()






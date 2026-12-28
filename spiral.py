import turtle
screen=turtle.Screen()
screen.bgcolor("black")
screen.title("spiral")
board=turtle.Turtle()
board.speed("fastest")
board.hideturtle()
colors=['red','green','magenta','white','orange']
for i in range(200):
    board.color(colors[i%len(colors)])
    board.width(3)
    board.forward(i*2)
    board.right(90)
turtle.done()
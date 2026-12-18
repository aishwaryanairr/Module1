
import turtle

# Set up the drawing canvas
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Colour Loop Artwork")

# Create turtle
pen = turtle.Turtle()
pen.speed(0)
pen.pensize(2)

# List of colours
colours = ["red", "orange", "yellow", "green",
           "blue", "purple", "pink", "cyan"]

# Function to draw one petal
def draw_petal():
    pen.circle(100, 60)
    pen.left(120)
    pen.circle(100, 60)
    pen.left(120)

# Draw colourful petals using a loop
for colour in colours:
    pen.color(colour)
    pen.begin_fill()

    draw_petal()

    pen.end_fill()
    pen.left(45)

# Hide turtle
pen.hideturtle()

# Keep the window open
turtle.done()

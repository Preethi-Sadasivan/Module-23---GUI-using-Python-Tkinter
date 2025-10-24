import turtle

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("lightblue")

# Create a turtle
square_turtle = turtle.Turtle()
square_turtle.pensize(3)
square_turtle.color("darkgreen")

# Draw a square
for _ in range(4):
    square_turtle.forward(100)  # Move forward by 100 units
    square_turtle.right(90)     # Turn right by 90 degrees

# Keep the window open until clicked
screen.exitonclick()
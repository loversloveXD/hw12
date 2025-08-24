import turtle

# Set up the screen
screen = turtle.Screen()
screen.title("Draw a Square")

# Create a turtle
t = turtle.Turtle()

# Draw a square
for _ in range(4):
    t.forward(100)  # Move forward by 100 units
    t.right(90)     # Turn right by 90 degrees

# Wait for the user to close the window
turtle.done()
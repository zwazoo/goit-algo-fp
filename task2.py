"""Draw a recursive Pythagoras-style tree using Python's turtle graphics."""

import turtle

def draw_branch(t, branch_length, level):
    if level == 0:
        return

    angle = 45

    t.forward(branch_length)

    # Draw the left subtree from the current branch tip.
    t.left(angle)
    draw_branch(t, branch_length * 0.7, level - 1)

    # Rotate through the trunk direction to draw the mirrored right subtree.
    t.right(2 * angle)
    draw_branch(t, branch_length * 0.7, level - 1)

    t.left(angle)
    t.backward(branch_length)

def draw_pythagoras_tree(recursion_level):
    window = turtle.Screen()
    window.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)
    t.left(90)

    t.penup()
    t.goto(0, -250)
    t.pendown()

    draw_branch(t, 100, recursion_level)

    turtle.done()

def main():
    print("Please enter the recursion level for the Pythagoras tree (fractal), integer > 0:")

    try:
        user_input = int(input("-> "))

        # for visualization purposes, we limit value to > 0 (0 level will just draw a line)
        if user_input <= 0:
            print("Recursion level must be > 0")
            return
        
        draw_pythagoras_tree(user_input)
    except ValueError:
        print("Please enter an integer.")
        return

if __name__ == "__main__":
    main()
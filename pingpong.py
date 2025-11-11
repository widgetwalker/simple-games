import turtle as t
# Screen setup
window = t.Screen()
window.title("Pong Game_$_dheer@j")
window.bgcolor("black")
window.setup(width=800, height=600)
window.tracer(0)  # Turns off screen updates
# Paddle A
left_paddle = t.Turtle()
left_paddle.speed(0)
left_paddle.shape("square")
left_paddle.color("white")
left_paddle.shapesize(stretch_wid=5, stretch_len=1)
left_paddle.penup()
left_paddle.goto(-350, 0)
# Paddle B
right_paddle = t.Turtle()
right_paddle.speed(0)
right_paddle.shape("square")
right_paddle.color("white")
right_paddle.shapesize(stretch_wid=5, stretch_len=1)
right_paddle.penup()
right_paddle.goto(350, 0)
# Ball
ball = t.Turtle()
ball.speed(0)
ball.shape("circle")
ball.color("white")
ball.penup()
ball.goto(0, 0)
ball.dx = 0.15
ball.dy = 0.15
# Pen for scorekeeping
pen = t.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("Player A: 0  Player B: 0", align="center", font=("Courier", 24, "normal"))
# Score variables
player_a_score = 0
player_b_score = 0
# Function to move left paddle up
def paddle_a_up():
    y = left_paddle.ycor()
    y += 20
    left_paddle.sety(y)
# Function to move left paddle down
def paddle_a_down():
    y = left_paddle.ycor()
    y -= 20
    left_paddle.sety(y)
# Function to move right paddle up
def paddle_b_up():
    y = right_paddle.ycor()
    y += 20
    right_paddle.sety(y)
# Function to move right paddle down
def paddle_b_down():
    y = right_paddle.ycor()
    y -= 20
    right_paddle.sety(y)
# Function to print final scores
def print_final_scores():
    print("Final Scores:")
    print("Player A: {}".format(player_a_score))
    print("Player B: {}".format(player_b_score))
    window.bye()  # Close the window
# Keyboard bindings
window.listen()
window.onkeypress(paddle_a_up, "w")
window.onkeypress(paddle_a_down, "s")
window.onkeypress(paddle_b_up, "Up")
window.onkeypress(paddle_b_down, "Down")
# Bind the close event to print final scores
window.getcanvas().winfo_toplevel().protocol("WM_DELETE_WINDOW", print_final_scores)
while True:
    window.update()
    # Move the ball
    ball.setx(ball.xcor() + ball.dx)
    ball.sety(ball.ycor() + ball.dy)
    # Border checking
    if ball.ycor() > 290:
        ball.sety(290)
        ball.dy *= -1
    if ball.ycor() < -290:
        ball.sety(-290)
        ball.dy *= -1
    # Scoring
    if ball.xcor() > 390:
        ball.goto(0, 0)
        ball.dx *= -1
        player_b_score += 1
        pen.clear()
        pen.write("Player A: {}  Player B: {}".format(player_a_score, player_b_score), align="center", font=("Courier", 24, "normal"))
    if ball.xcor() < -390:
        ball.goto(0, 0)
        ball.dx *= -1
        player_a_score += 1
        pen.clear()
        pen.write("Player A: {}  Player B: {}".format(player_a_score, player_b_score), align="center", font=("Courier", 24, "normal"))
    # Paddle collision
    if (ball.xcor() > 340 and ball.xcor() < 350) and (ball.ycor() < right_paddle.ycor() + 40 and ball.ycor() > right_paddle.ycor() - 40):
        ball.setx(340)
        ball.dx *= -1
    if (ball.xcor () < -340 and ball.xcor() > -350) and (ball.ycor() < left_paddle.ycor() + 40 and ball.ycor() > left_paddle.ycor() - 40):
        ball.setx(-340)
        ball.dx *= -1


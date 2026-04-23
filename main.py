from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time

screen = Screen()

screen.bgcolor("black")
screen.setup(800, 600)
screen.title("Pong Game")
screen.tracer(0)

r_paddle = Paddle((350, 0))
l_paddle = Paddle((-350, 0))

ball = Ball()

scoreboard = Scoreboard()

screen.listen()

screen.onkey(r_paddle.go_up, "Up")
screen.onkey(r_paddle.go_down, "Down")
screen.onkey(l_paddle.go_up, "w")
screen.onkey(l_paddle.go_down, "s")

game_on = True
while game_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()

    # Detecting collision on the wall
    if ball.ycor() > 280 or ball.ycor() < -280 :
        ball.bounce_y()

    # To detect collision with paddle
    if (ball.distance(r_paddle) < 50 and ball.xcor() > 320) or (ball.distance(l_paddle) < 50 and ball.xcor() < -320) :
        ball.bounce_x()

    # To detect if the right paddle misses the ball
    if ball.xcor() > 380 :
        ball.reset_position()
        scoreboard.l_point()

        if scoreboard.l_score == 5:
            scoreboard.show_winner("Left Player")
            game_on = False

    # To detect if the left paddle misses the ball
    if ball.xcor() < -380 :
        ball.reset_position()
        scoreboard.r_point()

        if scoreboard.r_score == 5:
            scoreboard.show_winner("Right Player")
            game_on = False



screen.exitonclick()
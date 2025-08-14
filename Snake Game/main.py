import time
from turtle import Screen, Turtle

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0) #nothing will happen and the screen will remain black until we call update method

# step 1: Create a snake body
starting_position = [(0,0), (-20,0), (-40,0)]

#segments is boxes
segments=[]

for position in starting_position:
    box1 = Turtle()
    box1.shape("square")
    box1.color("white")
    box1.penup()
    box1.goto(position)
    segments.append(box1)


game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    for seg in segments:
        seg.forward(20)

    # for seg_num in range (start= 2, stop= 0, step= -1): 2 is the length of the segment.
    # for seg_num in range (len(segments)-1, 0, -1):
    #     new_x = segments[seg_num - 1].xcor()
    #     new_y = segments[seg_num - 1].ycor()
    #     segments[seg_num].goto(new_x, new_y)







screen.exitonclick()
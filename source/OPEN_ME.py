from turtle import *
from math import *

def main():
    stylus = Turtle()

    stylus.speed(6)
    bgcolor("black")

    #right eye
    stylus.penup()
    stylus.forward(100)
    stylus.right(90)
    stylus.pendown()
    stylus.color("black", "gold")
    stylus.begin_fill()
    stylus.circle(100)
    stylus.end_fill()
    stylus.penup()
    stylus.left(90)
    stylus.forward(100)
    stylus.dot(160)

    stylus.backward(300)

    #left eye
    stylus.left(90)
    stylus.pendown()
    stylus.begin_fill()
    stylus.circle(100)
    stylus.end_fill()
    stylus.penup()
    stylus.left(90)
    stylus.forward(100)
    stylus.dot(160)

    stylus.backward(200)

    stylus.left(90)
    stylus.forward(200)
    stylus.color("white", "black")
    stylus.pendown()

    #nose
    stylus.begin_fill()
    stylus.penup()
    stylus.forward(30)
    stylus.pendown()
    stylus.left(90 + (asin(30/50) * 180/pi))
    stylus.forward(50)
    stylus.left(90 + (asin(40/50) * 180/pi))
    stylus.forward(80)
    stylus.left(90 + (asin(40/50) * 180/pi))
    stylus.forward(50)
    stylus.left(90 + (asin(30/50) * 180/pi))
    stylus.end_fill()

    #mouth
    top_mouth = stylus.pos()
    stylus.left(180)
    stylus.circle(100, 135)
    right_mouth = stylus.pos()
    stylus.penup()
    stylus.goto(top_mouth)
    stylus.pendown()
    stylus.right(135)
    stylus.circle(-100, 135)
    left_mouth = stylus.pos()
    stylus.penup()

    #white spot under mouth
    stylus.goto(top_mouth)
    stylus.color("white", "white")
    stylus.pendown()
    stylus.begin_fill()
    stylus.setheading(270)
    stylus.circle(-100, 135)
    stylus.setheading(301)
    stylus.circle(200, 119)
    stylus.goto(right_mouth)
    stylus.setheading(225)
    stylus.circle(-100, 135)
    stylus.end_fill()
    stylus.penup()

    #baby tongue
    stylus.goto(top_mouth)
    stylus.pendown()
    stylus.begin_fill()
    stylus.setheading(270)
    stylus.circle(100, 45)
    stylus.color("white", "pink")
    stylus.right(90)
    stylus.circle(-41, 90)
    stylus.right(90)
    stylus.circle(100, 45)
    stylus.end_fill()

    #writing
    stylus.penup()
    stylus.goto(top_mouth)
    stylus.towards(0,0)
    stylus.forward(600)
    stylus.write('"JAVA"', False, 'center', ('Times New Roman', 24, 'bold'))
    stylus.backward(50)
    stylus.write("MERRY CHRISTMAS BRIANNA!!!", False, 'center', ('Times New Roman', 24, 'bold'))
    stylus.backward(200)
    stylus.write("You are an amazing woman who I feel so happy \n"
                 "to be with every day. I love your passion for being so \n"
                 "hands-on with homemade gifts it inspired me to try my \n"
                 "hand at creating this lol. I love you and I look forward \n"
                 "to the New Year together!!! \n\n Love, \n\n Brandon", False, 'center', ('Times New Roman', 12, 'normal'))

main()
input("prompt: Press Enter to quit")

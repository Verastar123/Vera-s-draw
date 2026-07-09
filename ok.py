from turtle import *

tur_ok = Turtle()
tur_ok.color('blue')
tur_ok.pensize(5)
tur_ok.shape('circle')
tur_ok.speed(0)

def draw_ok(x,y):
    tur_ok.goto(x,y)

def ok_move(x,y):
    tur_ok.penup()
    tur_ok.goto(x,y)
    tur_ok.pendown()

def ok_up():
    tur_ok.goto(tur_ok.xcor(),tur_ok.ycor()+9)
def ok_down():
    tur_ok.goto(tur_ok.xcor(),tur_ok.ycor()-9)
def ok_right():
    tur_ok.goto(tur_ok.xcor()+9,tur_ok.ycor())
def ok_left():
    tur_ok.goto(tur_ok.xcor()-9,tur_ok.ycor())

def ok_red():
    tur_ok.color('red')
def ok_green():
    tur_ok.color('green')
def ok_orange():
    tur_ok.color('orange')
def ok_blue():
    tur_ok.color('blue')
tur_ok.ondrag(draw_ok)

scr = Screen()
scr.listen()

scr.onkey(ok_green,'g')
scr.onkey(ok_red,'r')
scr.onkey(ok_orange,'o')
scr.onkey(ok_blue,'b')

scr.onkey(ok_up,'Up')
scr.onkey(ok_down,'Down')
scr.onkey(ok_right,'Right')
scr.onkey(ok_left,'Left')

scr.onkey(ok_up,'w')
scr.onkey(ok_down,'s')
scr.onkey(ok_right,'d')
scr.onkey(ok_left,'a')


scr.onscreenclick(ok_move)

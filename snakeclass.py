from turtle import Turtle
class Snake:
    def __init__(self):
        self.position=[(-40,0),(-20,0),(0,0)]
        self.turtle=[]
        self.create_snake()
    def create_snake(self):
        for i in range(len(self.position)):
            new_turtle=Turtle('square')
            new_turtle.color('white')
            new_turtle.penup()
            new_turtle.goto(self.position[i])
            self.turtle.append(new_turtle)
    def move(self):
        for i in range(len(self.turtle)-1):
            self.turtle[i].goto(self.turtle[i+1].pos())
        self.turtle[-1].forward(20)
    def up(self):
        if self.turtle[-1].heading !=(270):
            self.turtle[-1].setheading(90)
    def down(self):
        if self.turtle[-1].heading !=(90):
            self.turtle[-1].setheading(270)
    def left(self):
        if self.turtle[-1].heading != (0):
            self.turtle[-1].setheading(180)
    def right(self):
        if self.turtle[-1].heading !=(180):
            self.turtle[-1].setheading(0)
    def extend(self):
        new_turtle=Turtle('square')
        new_turtle.color('white')
        new_turtle.penup()
        new_turtle.goto(self.turtle[0])
        self.turtle.insert(0,new_turtle)

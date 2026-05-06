import turtle as t
import random as r

class Food(t.Turtle):
    def __init__(self):
        super().__init__(shape="turtle")
        #Setup the turtle properties here
        self.color("red")
        self.penup()
        
    def __str__(self):
        return f"Food object currently at {self.pos()}"
    
    def refresh(self):
        #Pick random coordinates and move food there
        newX = r.randint(-290,290)
        newY = r.randint(-290,290)
        self.goto(newX,newY)
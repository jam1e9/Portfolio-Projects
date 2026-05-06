import turtle as t

class Snake:
    def __init__(self, upKey, downKey, leftKey, rightKey):
        #controls
        self.upKey = upKey
        self.downKey = downKey
        self.leftKey = leftKey
        self.rightKey = rightKey
        
        self.head= t.Turtle(shape="square")
        self.head.penup()
        self.head.direction = "stop"
        self.head.speed = 1
        self.bodyParts = []
        self.score = 0
    
    def __str__(self):
        return f"Snake with {len(self.bodyParts)} segments."

    def move(self):
        if self.head.direction == "up":  #"up" is us setting a string value
            self.head.sety(self.head.ycor()+20) #reset the y value to be up 20 units
        elif self.head.direction == "down":  
            self.head.sety(self.head.ycor()-20) #reset the y value to be up 20 units
        elif self.head.direction == "left":  
            self.head.setx(self.head.xcor()-20) #reset the x value to be up 20 units
        elif self.head.direction == "right": 
            self.head.setx(self.head.xcor()+20) #reset the x value to be up 20 units
        #move the body parts - moving the butt to the neck
        for i in range(len(self.bodyParts)-1,0,-1):
            newX=self.bodyParts[i-1].xcor()  #get the x coordinate of next bodyPart
            newY=self.bodyParts[i-1].ycor()  #get the y coordinate of next bodyPart
            self.bodyParts[i].teleport(newX,newY)
    
    def up(self):
        if self.head.direction!="down":
            self.head.direction="up"
    #move down
    def down(self):
        if self.head.direction!="up":
            self.head.direction="down"
    #move left
    def left(self):
        if self.head.direction!="right":
            self.head.direction="left"
    #move right
    def right(self):
        if self.head.direction!="left":
            self.head.direction="right"
    
    def movement(self):
        t.Screen().onkeypress(self.up, self.upKey)
        t.Screen().onkeypress(self.down,self.downKey)
        t.Screen().onkeypress(self.left, self.leftKey)
        t.Screen().onkeypress(self.right, self.rightKey)

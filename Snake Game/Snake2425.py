#import section
import turtle as t
import time
import random as r
from food import Food
import Snake
from Snake import Snake
import time

#global var or objects or game configurations
delay=0.2
bodyParts=[]
score = 0
game1Check = False
game2Check = False
colorList = ["blue","maroon1","red","purple","olivedrab1","gold1"]

#screen orientation
wn = t.Screen()
wn.tracer(0)
wn.bgcolor("ivory4")
wn.setup(width=600,height=600)  #but can make your screen fullscreen

#scoreKeeper player1 or solo
scoreKeeper1 = t.Turtle()
scoreKeeper1.hideturtle()
scoreKeeper1.speed(0)
scoreKeeper1.teleport(-wn.window_width()/2+60, wn.window_height()/2-40)

#scoreKeeper player2
scoreKeeper2 = t.Turtle()
scoreKeeper2.hideturtle()
scoreKeeper2.speed(0)
scoreKeeper2.teleport(wn.window_width()/2-60, wn.window_height()/2-40)

#objects, snakes are initilaized in gamemode functions
food = Food()

#gamemode turtles init
mode1 = t.Turtle(shape="circle")
mode1.hideturtle()
mode1.speed(0)
mode1.teleport(-255,30)
mode1.color("cyan1")
mode1.write("Press 1 for solo mode",font=(35))

mode2 = t.Turtle(shape="circle")
mode2.hideturtle()
mode2.speed(0)
mode2.teleport(135,30)
mode2.color("Gold")
mode2.write("Press 2 for VS mode",font=(35))


###### FUNCTIONS ######

#gamemodes
def game1():
    global game1Check
    game1Check = True
    #create players
    global snake
    snake = Snake("w","s","a","d")
    snake.movement()
    #start game
    mode1.clear()
    mode2.clear()
    print(f'''
    CONTROLS

    UP - {snake.upKey}
    DOWN - {snake.downKey}
    LEFT - {snake.leftKey}
    RIGHT - {snake.rightKey}
    ''')
    #mainloop
    while True:
        wn.update()                             
        checkCollisions(snake)                  
        snake.move()                            
        time.sleep(delay)
    
def game2():
    global game2Check
    game2Check = True
    #create players
    global snake
    global snakeVS
    snake = Snake("w","s","a","d")
    snakeVS = Snake("Up", "Down", "Left", "Right")
    snake.movement()
    snakeVS.movement()
    #start game
    goToSpawn(snakeVS)
    mode1.clear()
    mode2.clear()
    print(f'''
    CONTROLS
    
    player1
    UP - {snake.upKey}
    DOWN - {snake.downKey}
    LEFT - {snake.leftKey}
    RIGHT - {snake.rightKey}
    
    player2
    UP - {snakeVS.upKey}
    DOWN - {snakeVS.downKey}
    LEFT - {snakeVS.leftKey}
    RIGHT - {snakeVS.rightKey}
    ''')
    #mainloop
    while True:
        wn.update()                             
        checkCollisions(snake)                       
        checkCollisions(snakeVS)    
        snake.move()
        snakeVS.move()                           
        time.sleep(delay)

#spawn
def goToSpawn(player):  #technically dosen't check for snakeVS, prevents throwing errors if no snakeVS
    if player == snake:
        player.head.teleport(0,0)
    else:
        player.head.teleport(0,140)  #use numbers divisible by 20, 20 = one block size

#game over
def hideTheBodyParts(player):
    global bodyParts  #Python cheat - where you tell the f(x) that is a global var
    goToSpawn(player)
    player.head.direction="stop"
    for eachBodyPart in bodyParts:
        eachBodyPart.hideturtle()
    player.bodyParts=[]
    
    #could add: score, sounds, say game over

def checkCollisions(player):
        #check for collision (wall, food, body)
    #   wall collision
    #       top             bottom                 right                left
    if player.head.ycor()>290 or player.head.ycor()<-290 or player.head.xcor()>290 or player.head.xcor()<-290:
        hideTheBodyParts(player)
        reset()
        
    #food collision - distance btwn the head and food
    if player.head.distance(food) < 20:            #distance() finds the length between the object
        food.teleport(r.randint(-290,290),r.randint(-290,290))
        bodyPart = t.Turtle(shape="square")
        bodyPart.color(r.choices(colorList))
        bodyPart.speed(0)
        bodyPart.penup()
        bodyParts.append(bodyPart)
        player.bodyParts.append(bodyPart)
        updateScore()
        speedUp(player)
        
    #self body collision
    for eachBodyPart in player.bodyParts:
        if player.head.distance(eachBodyPart)<10:
            hideTheBodyParts(player)
    
    #player and player collision
    

    #move the neck
    if len(player.bodyParts)>0:
            newX = player.head.xcor()
            newY = player.head.ycor()
            neck = player.bodyParts[0]
            neck.teleport(newX,newY)

#score functions
fontSetup = "Times New Roman",30,"normal"
def updateScore():
    global score
    score += 1
    scoreKeeper1.clear()
    scoreKeeper1.write(f"Score: {score}",font=("Times New Roman",30,"normal"))
def reset():
    global score
    global delay
    score = 0
    delay=0.2
    scoreKeeper1.clear()
    scoreKeeper1.write(f"Score: {score}",font=fontSetup)
        

#speed up after time
def speedUp(player):
    if score%5==0:
        global delay
        player.head.speed+=1
        delay-=0.03


###### RUN MAINLOOP ######

#menu
wn.onkeypress(game1,"1")
wn.onkeypress(game2,"2")

#listen to key presses
wn.listen()

#title
wn.title("Snake Game")

#keep window open
wn.mainloop()
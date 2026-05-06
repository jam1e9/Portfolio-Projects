#Ideas TODO
    #random coordinates
    #disappear after click
    #bigger turtle
    #change colors after disappear
    #how to click on screen
    #score, timer, add challenge


#import
import turtle as t
import random as r

#global var/object
wn = t.Screen()

fontSetup = ("Times New Roman",30,"normal")

time = 30
interval = 1000
ticky = t.Turtle()
ticky.ht()
ticky.speed(0)
ticky.teleport(-wn.window_height()//2+20,wn.window_width()//2-140)

score = 0
scoreKeeper = t.Turtle()
scoreKeeper.hideturtle()
scoreKeeper.speed(0)
scoreKeeper.teleport(-wn.window_height()//2+20,wn.window_width()//2-240)

reufas = t.Turtle(shape="turtle")
reufas.color("orange")

#fuctions
def reufasIsClicked(x,y):
    updateScore()
    moveReufas()
    print("reufas is clicked")
    print(f"@ {x},{y}")

def moveReufas():
    newX = r.randint(-wn.window_width()//2,wn.window_width()//2)
    newY = r.randint(-wn.window_height()//2,wn.window_height()//2)
    reufas.goto(newX,newY)
    reufas.clear()

def updateScore():
    global score
    score += 1
    scoreKeeper.clear()
    scoreKeeper.write(f"Score: {score}",font=("Times New Roman",30,"normal"))

def updateTimer():
    global time
    time -= 1
    ticky.clear()
    if time <= 0:
        reufas.teleport(999999,999999)
        gameOver()
    else:
        ticky.write(f"Time: {time}",font=fontSetup)
        ticky.getscreen().ontimer(updateTimer,interval)

def gameOver():
    reufas.ht()
    ticky.write("Game over",font=fontSetup)

#commands
reufas.onclick(reufasIsClicked)
wn.ontimer(updateTimer,interval)



#mainloop


wn.mainloop()
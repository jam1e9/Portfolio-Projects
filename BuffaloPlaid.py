#imports
import turtle

#global varriables/obejcts
painter = turtle.Turtle()
wn = turtle.Screen()
colour = "black"

#functions


#mainloop
painter.speed(0)
wn.bgcolor("azure")
painter.shape("square")

for r in range(8):                      #rows
    for c in range(8):                  #columns
        painter.teleport(50*c,50*r)
        if c != 0:
            if colour == "black":
                colour = "red"
            else:
                colour = "black"
            painter.color(colour)
        painter.stamp()

wn.mainloop()
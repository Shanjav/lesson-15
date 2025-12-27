import pgzrun
import random

WIDTH = 400 
HEIGHT = 400
TITLE = "HIT YUGI TO WIN!!!"
yugi = Actor("target")
yugi.pos=(50,50)

def draw():
    screen.clear()
    screen.fill(color = "black")
    yugi.draw()


pgzrun.go()
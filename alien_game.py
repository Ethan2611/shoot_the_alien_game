import pgzrun #import pygame
import random #importing random
TITLE="Alien Shooter" #creating a title
WIDTH=500 #setting the wdith of the screen
HEIGHT=500 #setting the height of the screen

alienimage=Actor("alien.png") #loading the image
def draw(): #creating a draw function
    screen.clear() #creating the screen
    screen.fill(color="light blue") #setting the screen colour
    alienimage.draw() #drawing the image
    screen.draw.text("Good Shot",(50,100),color="white")

def on_mouse_down(pos):
    if alienimage.collidepoint(pos):
        alienimage.x=random.randint(50,450)
        alienimage.y=random.randint(50,450)
        
pgzrun.go() #running the pygame


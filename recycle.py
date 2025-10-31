import pgzrun
import random

WIDTH= 800
HEIGHT= 600
CENTREX= WIDTH/2
CENTREY= HEIGHT/2
CENTRE=(CENTREX,CENTREY)
FINALLVL=6
STARTSPEED=10
ITEMS= ["battery","chips","bag","bottle"]

game_over= False
game_complete= False
current_lvl=1
items= []
animations= []



def draw():
    global game_over , game_complete , items
    screen.clear()
    screen.blit("bg",(0,0))
    if game_over:
        display_message("Gameover","Try again")

    elif game_complete:
        display_message("Congrats","You won")
    
    else:
        for i in items:
            i.draw()


pgzrun.go()

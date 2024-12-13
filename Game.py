

import pygame
import sys

from fontTools.designspaceLib import posix

pygame.init()

# Fenster erstellen
width = 1500
height = 800
screen = pygame.display.set_mode((width, height))

pygame.display.is_fullscreen()
# Name des Fensters
pygame.display.set_caption("GUERILLA")
# Transparency managment variable
surface = pygame.Surface((width,height), pygame.SRCALPHA)# manage the transparency of all the collision rectangle
surface2 = pygame.Surface((width,height), pygame.SRCALPHA)# manage the transparency of all the collision rectangle


x = 0
y = 0
# ------spielfled Material----
stein = pygame.image.load("brick/bric20.png")
bg = pygame.image.load("bg/bg.png")

# -------------Player Materials----------
# Move Images
fig_recht = [pygame.image.load("f1/rg1.png"), pygame.image.load("f1/rg2.png"), pygame.image.load("f1/rg3.png"),
             pygame.image.load("f1/rg4.png"), pygame.image.load("f1/rg5.png"),
             pygame.image.load("f1/rg6.png"), pygame.image.load("f1/rg7.png"), pygame.image.load("f1/rg8.png")]
fig_links = [pygame.image.load("f1/lf1.png"), pygame.image.load("f1/lf2.png"), pygame.image.load("f1/lf3.png"),
             pygame.image.load("f1/lf4.png"),
             pygame.image.load("f1/lf5.png"), pygame.image.load("f1/lf6.png"), pygame.image.load("f1/lf7.png"),
             pygame.image.load("f1/lf8.png")]
fig_oben = [pygame.image.load("f1/up1.png"), pygame.image.load("f1/up2.png"), pygame.image.load("f1/up3.png"),
            pygame.image.load("f1/up4.png"), pygame.image.load("f1/up5.png"), pygame.image.load("f1/up6.png"),
            pygame.image.load("f1/up7.png"), pygame.image.load("f1/up8.png")]
fig_unter = [pygame.image.load("f1/dw1.png"), pygame.image.load("f1/dw2.png"), pygame.image.load("f1/dw3.png"),
             pygame.image.load("f1/dw4.png"), pygame.image.load("f1/dw5.png"), pygame.image.load("f1/dw6.png"),
             pygame.image.load("f1/dw7.png"), pygame.image.load("f1/dw8.png"), ]
fig_dow = pygame.image.load("f1/dw1.png")

balle = pygame.image.load("balle/ball_blue.png")
surface_balle = pygame.Surface((width,height))

# Stelle der Figure
x_fig = 320
y_fig = 320
speed = 1
fps = 64  # frame per second

# collision foonctions
coord = set()  # set of all the positions of Brics
'''def colision(rect1,rect2,a,b):
    if rect1.colliderect(rect2):
        return pygame.draw.rect(screen, ('red'),(a-1, b-1, 34, 34))'''


# colision rectangles
def wall_rect(a1, b1):
    'create rectangle around the wall'

    retstein_col = pygame.draw.rect(surface, (0,0,0, 0),
                                    (a1 - 1, b1 - 1, 34, 34))  # Colison rectangle for the wall
    return retstein_col


def player_rect():
    'create rectangle around the player'
    fig_rect_col = pygame.draw.rect(surface, (0, 0, 0, 0), (x_fig, y_fig, 32, 32))  # Coliisonrectangle for the player
    return fig_rect_col


# creation of bullet
'''def bullet(direct_x, direct_y):
    'this function manage the bullet'
    global balle
    speed2 = 5
    xb = x_fig+16
    yb =y_fig +16
    lifetime = 15
    bg.blit(balle, (xb, yb))
    xb += direct_x * speed2
    yb += direct_y * speed2'''
#------test bullet with classes
class bullet(object):
    def __init__(self, start_x, start_y):
        self.start_x = start_x
        self.start_y = start_y
        self.showbullet(self.start_x, self.start_y)
    def showbullet(self,pos_x,pos_y):
        pygame.draw.rect(screen, (0, 0, 0, 0), (pos_x, pos_y, 10, 10))
    def move(self, direct_x, direct_y):
        for i in range (16):#*****************************************************************************************
            m_x = direct_x * x_fig+i
            m_y = direct_y * y_fig+i
            self.showbullet(m_x,m_y)



def call_bullet():
    global up, down, left, right
    'this function call a bullet'
    ball = bullet(x_fig, y_fig)#********************************************
    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE]:
        if up == True and down == False and left == False and right == False:
          # the bullet move downward
            #bullet(0, -1)
            ball.move(0,-1)#******************************************

        elif up == False and down == True and left == False and right == False:
            # the bullet move upward
            bullet(0, 1)
        elif up == False and down == False and left == True and right == False:
            # the bullet move downward
            bullet(-1, 0)
        elif up == False and down == False and left == False and right == True:
            # the bullet move downward
            bullet(1, 0)
        else:
            # the bullet move upward
            bullet(0, 1)






def spieler():
    global x_fig, y_fig, left, right, up, down, speed, coord, bg

    # direction test
    left = False
    right = False
    up = False
    down = False
    keys = pygame.key.get_pressed()
    for move in range(0, 16):

        # ------keys of move----

        if keys[pygame.K_UP]:
            screen.blit(fig_oben[move // 2], (x_fig, y_fig))
            y_fig = max(0, y_fig - speed)
            up = True
            down = False
            left = False
            right = False
            call_bullet()

            print('haut', up)


        elif keys[pygame.K_DOWN]:
            screen.blit(fig_unter[move // 2], (x_fig, y_fig))
            y_fig = min(height, y_fig + speed)
            down = True
            up = False
            left = False
            right = False
            call_bullet()

            print('bas')

        elif keys[pygame.K_LEFT]:
            screen.blit(fig_links[move // 2], (x_fig, y_fig))
            x_fig = max(0, x_fig - speed)
            left = True
            right = False
            up = False
            down = False
            call_bullet()

            print('gauche')

        elif keys[pygame.K_RIGHT]:
            screen.blit(fig_recht[move // 2], (x_fig, y_fig))
            x_fig = min(width, x_fig + speed)
            right = True
            up = False
            down = False
            left = False
            call_bullet()

            print('droite')


        else:
            screen.blit(fig_dow, (x_fig, y_fig))
            if keys[pygame.K_SPACE]: call_bullet() #draw bullet


        # ---------verification of collision
        for (a, b) in coord:
            # wall_rect(a, b)
            if up and wall_rect(a, b).colliderect(player_rect()):
                'Top colision '
                # colision(wall_rect(a, b), player_rect(), x_fig, y_fig)
                y_fig = b + 35


            elif down and wall_rect(a, b).colliderect(player_rect()):
                'Bottom Collision'
                # colision(wall_rect(a, b), player_rect(), x_fig, y_fig)
                y_fig = b - 33
            elif left and wall_rect(a, b).colliderect(player_rect()):
                'Left Collision'
                # colision(wall_rect(a, b), player_rect(), x_fig, y_fig)
                x_fig = a + 33
            elif right and wall_rect(a, b).colliderect(player_rect()):
                'Left Collision'
                # colision(wall_rect(a, b), player_rect(), x_fig, y_fig)
                x_fig = a - 33
    playtime()# draw the play time
    pygame.display.flip()


#------------------spielfeld------------------------
# Spielfeld Datei offnen
spielfelder = ["spielfeld1.txt", "spielfeld2.txt", "spielfeld3.txt"]

def draw_spielfeld(f):
    'Draw the Game field in function of the Binary-text file'
    global x, y, stein_rect_col, coord
    x, y = 0, 0
    screen.blit(bg, (0, -980))
    with open(spielfelder[f], "r") as f:  # Datei Spielfeld lesen als f und
        feld = f.readlines()  # in der Variable 'feld' speichern. 'feld' ist deswegen eine Liste von aller Element der Datei
    # Sachen auf das Spielfeld malen.
    # Wir betrachten ein Element der Liste Feld als 'zeile', was eine Menge von 1 und 0 ist
    for zeile in feld:

        # Durchlauf über das Element in 'zeile'
        for i in range(0, len(zeile) - 1):
            pos = zeile[i]  # 'pos' repräsentiert ein Element in zeile entweder 1 oder 0
            # wir wollen eine Wand lassen für den 1 und die Straße für den 0, dann die länge x und die Breite y der Wand wird inkrementiert bis die dimension des Bildschirm.
            if pos == "1":
                coord.add((x, y))  # save all the positions of Blocks
                screen.blit(stein, (x, y))
                x += stein.get_width()

            else:
                x += stein.get_width()
        x = 0
        y += stein.get_height()
    return coord, print(coord)  # return the positions of Blocks

#--------Menu-----------------
runMenu = True
runGame = True
champ =0
#draw a menu
#usefull button
menu_image = pygame.image.load("menu/menu.jpg")
b_back = pygame.image.load("Buttons/button_back.png")
b_help = pygame.image.load("Buttons/button_help.png")
b_play = pygame.image.load("Buttons/button_play.png")
b_save = pygame.image.load("Buttons/button_save.png")
b_load = pygame.image.load("Buttons/button_load.png")
b_quit = pygame.image.load("Buttons/button_quit.png")
b_info = pygame.image.load("Buttons/button_info.png")
# definition of the menu
def menu():
    'this function manage the menu'
    global runMenu, runGame
    pygame.mixer.init()
    #loading of usefull musics

    pygame.mixer.music.load("sound/button/beep4.wav")


    while runMenu:
        #prinnting of text
        show_text(menu_image, 'GURILLA', police='Warning')# title


        pos = pygame.mouse.get_pos()# return the mouse position
        keys = pygame.key.get_pressed()
        screen.blit(menu_image, (0, -100))

        #Buttons for the Choice of the field
        bout1 = pygame.draw.rect(screen, ('dark green'), (50, 500, 150, 50))
        bout2 = pygame.draw.rect(screen, ('dark blue'), (50, 600, 150, 50))
        bout3 = pygame.draw.rect(screen, ('#DED10D'), (50, 700, 150, 50))

        #Texte on Button
        text1= show_text(objekt =screen, text ='Spielfeld 1',size = 20, position=(120, 520), color='white')
        text2 = show_text(objekt =screen, text='Spielfeld 2',size = 20, position=(120, 620), color='white')
        text3 = show_text(objekt =screen, text='Spielfeld 3',size = 20, position=(120, 720), color='white')
        if bout1.collidepoint(pos):

            pygame.draw.rect(screen, ('green'), (50, 500, 150, 50))
            pygame.mixer.music.play(2)
            pygame.mixer.music.set_volume(0.1)

            if pygame.mouse.get_pressed()[0] == 1:
                pygame.time.delay(1000)
                champ = 0
                runMenu = False
        if bout2.collidepoint(pos):
            pygame.draw.rect(screen, ('blue'), (50, 600, 150, 50))
            pygame.mixer.music.play(2)
            pygame.mixer.music.set_volume(0.1)
            if pygame.mouse.get_pressed()[0] == 1:
                pygame.time.delay(1000)
                champ = 1
                runMenu = False
        if bout3.collidepoint(pos):
            pygame.draw.rect(screen, ('#FFF00F'), (50, 700, 150, 50))
            pygame.mixer.music.play(2)
            pygame.mixer.music.set_volume(0.1)
            if pygame.mouse.get_pressed()[0] == 1:
                pygame.time.delay(1000)
                champ = 2
                runMenu = False
        pygame.display.update()

        #close the game
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                # Game is over
                sys.exit()
#-----------------------------------------
#----------score management---------------------

def score_bande():
    bande = pygame.draw.rect(surface, ('gray'), (0, 640, 1600, 200))
    midelline = pygame.draw.rect(surface, ('white'), (750, 640, 5, 400))
    top_line = pygame.draw.rect(surface, ('white'), (0, 640, 1600, 5))
    bottom_line = pygame.draw.rect(surface, ('white'), (0, 795, 1600, 5))
    left_line = pygame.draw.rect(surface, ('white'), (0, 640, 5, 400))
    right_line = pygame.draw.rect(surface, ('white'), (1495, 640, 5, 400))

#title of the game
def show_text(objekt, text='GUERILLA',size=120, color =('#EDDF0E'), position=(750, 250), police ='Arial'):
    'this function simplfy the drawing of tex on screen'
    global menu_image
    game_name =text
    police_local = pygame.font.SysFont(police, size)
    text_surface = police_local.render(game_name, True, color)

    text_rect = text_surface.get_rect()
    objekt.blit(text_surface, text_surface.get_rect(center = position))

#--------play time------
def playtime():
    'this function set and draw the play time'
    second = pygame.time.get_ticks() // 1000
    minute  =pygame.time.get_ticks() // 60000
    minute = 0
    if second >=60:
        second -= 60
        time = str(minute) + ':' + str(second)
    else:
        time = str(minute) + ':' + str(second)
    show_text(screen,time,30, position=(750,60),color= ('white'), police='Warning')



#-----------calling on functions-----------------------

score_bande()# Score and infos area

#call of the menue
menu()

pygame.mixer.music.load("sound/music.mid")
pygame.mixer.music.play(-1)

# Die Spielschleife(Das Zentrale Element des Spiels)
while runGame:

    draw_spielfeld(champ)
    spieler()

    screen.blit(surface, (0, 0))


    #print(coord)



    pygame.display.update()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            # Game is over
            runGame = False
            sys.exit()
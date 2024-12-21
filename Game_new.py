import pygame
import sys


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
#Player one
# Move Images
fig_recht1 = [pygame.image.load("f1/rg1.png"), pygame.image.load("f1/rg2.png"), pygame.image.load("f1/rg3.png"),
             pygame.image.load("f1/rg4.png"), pygame.image.load("f1/rg5.png"),
             pygame.image.load("f1/rg6.png"), pygame.image.load("f1/rg7.png"), pygame.image.load("f1/rg8.png")]
fig_links1 = [pygame.image.load("f1/lf1.png"), pygame.image.load("f1/lf2.png"), pygame.image.load("f1/lf3.png"),
             pygame.image.load("f1/lf4.png"),
             pygame.image.load("f1/lf5.png"), pygame.image.load("f1/lf6.png"), pygame.image.load("f1/lf7.png"),
             pygame.image.load("f1/lf8.png")]
fig_oben1 = [pygame.image.load("f1/up1.png"), pygame.image.load("f1/up2.png"), pygame.image.load("f1/up3.png"),
            pygame.image.load("f1/up4.png"), pygame.image.load("f1/up5.png"), pygame.image.load("f1/up6.png"),
            pygame.image.load("f1/up7.png"), pygame.image.load("f1/up8.png")]
fig_unter1 = [pygame.image.load("f1/dw1.png"), pygame.image.load("f1/dw2.png"), pygame.image.load("f1/dw3.png"),
             pygame.image.load("f1/dw4.png"), pygame.image.load("f1/dw5.png"), pygame.image.load("f1/dw6.png"),
             pygame.image.load("f1/dw7.png"), pygame.image.load("f1/dw8.png"), ]
fig_dow1 = pygame.image.load("f1/dw1.png")

#Player one
# Move Images
fig_recht2 = [pygame.image.load("f2/rg1.png"), pygame.image.load("f2/rg2.png"), pygame.image.load("f2/rg3.png"),
             pygame.image.load("f2/rg4.png"), pygame.image.load("f2/rg5.png"),
             pygame.image.load("f2/rg6.png"), pygame.image.load("f2/rg7.png"), pygame.image.load("f2/rg8.png")]
fig_links2 = [pygame.image.load("f2/lf1.png"), pygame.image.load("f2/lf2.png"), pygame.image.load("f2/lf3.png"),
             pygame.image.load("f2/lf4.png"),
             pygame.image.load("f2/lf5.png"), pygame.image.load("f2/lf6.png"), pygame.image.load("f2/lf7.png"),
             pygame.image.load("f2/lf8.png")]
fig_oben2 = [pygame.image.load("f2/up1.png"), pygame.image.load("f2/up2.png"), pygame.image.load("f2/up3.png"),
            pygame.image.load("f2/up4.png"), pygame.image.load("f2/up5.png"), pygame.image.load("f2/up6.png"),
            pygame.image.load("f2/up7.png"), pygame.image.load("f2/up8.png")]
fig_unter2 = [pygame.image.load("f2/dw1.png"), pygame.image.load("f2/dw2.png"), pygame.image.load("f2/dw3.png"),
             pygame.image.load("f2/dw4.png"), pygame.image.load("f2/dw5.png"), pygame.image.load("f2/dw6.png"),
             pygame.image.load("f2/dw7.png"), pygame.image.load("f2/dw8.png"), ]
fig_dow2 = pygame.image.load("f2/dw1.png")



# Stelle der Figuren
#player_one
x_fig = 1400
y_fig = 500
speed = 2
#player two
x_fig2 = 50
y_fig2 = 50
spee2d = 2

fps = 64  # frame per second

# collision foonctions
coord = set()  # set of all the positions of


# colision rectangles
def wall_rect(a1, b1):
    'create rectangle around the wall'

    retstein_col = pygame.draw.rect(surface, (0,0,0, 0),
                                    (a1 - 1, b1 - 1, 32, 32))  # Colison rectangle for the wall
    return retstein_col


def player_rect(posx,posy):
    'create rectangle around the player'
    fig_rect_col = pygame.draw.rect(surface, (0, 0, 0, 0), (posx,posy, 32, 32))  # Coliisonrectangle for the player
    return fig_rect_col
#----------------Bullet Management-------------------------------

boullet = pygame.image.load("balle/ball_blue.png")# bullet image
balls = []  # Array for saving the balls


# Function for the Ball move
def bal_move(direct_x, direct_y, xm, ym):
    """
    Add a ball with a direction

    direct_x, direct_y : ball's Direction  (-1, 0 or 1).
    xm, ym : Ball initiale Position .
    """
    global balls
    speed = 5  # ball velocity
    balls.append({"x": xm, "y": ym, "dx": direct_x * speed, "dy": direct_y * speed})



# Call ball function
def call_bullet(a, b,c,d):
    """
    creation of a ball at the position (a, b),
    in relation with the position of the player (up, down, left, right).
    """
    global up, down, left, right

    keys = pygame.key.get_pressed()

    if keys[pygame.K_KP0]:  # Si la touche espace est pressée
        if up:
            bal_move(0, -1, a, b)  # La balle va vers le haut
        elif down:
            bal_move(0, 1, a, b)  # La balle va vers le bas
        elif left:
            bal_move(-1, 0, a, b)  # La balle va vers la gauche
        elif right:
            bal_move(1, 0, a, b)  # La balle va vers la droite
    if keys[pygame.K_SPACE]:  # Si la touche espace est pressée
        if up2:
            bal_move(0, -1, c, d)  # La balle va vers le haut
        elif down2:
            bal_move(0, 1, c, d)  # La balle va vers le bas
        elif left2:
            bal_move(-1, 0, c, d)  # La balle va vers la gauche
        elif right2:
            bal_move(1, 0, c, d)  # La balle va vers la droite


# ------------updating the ball position
def update_balls():
    """
    Update all the positon of the ball
    """
    global balls, coord
    for ball in balls[:]:  # Copie pour éviter des conflits lors de la suppression
        ball["x"] += ball["dx"]
        ball["y"] += ball["dy"]

        # check if the ball is out of screen
        if ball["x"] < 0 or ball["x"] > width or ball["y"] < 0 or ball["y"] > height:
            balls.remove(ball)
            continue

        #check the collision
        for (a, b) in coord:
            mur_rect = wall_rect(a, b)  # Rectangle du mur
            balle_rect = pygame.Rect(ball["x"] - 5, ball["y"] - 5, 10, 10)  # Rectangle de la balle
            if mur_rect.colliderect(balle_rect):
                balls.remove(ball)  # Supprime la balle si elle touche un mur
                break


# Fonction pour dessiner les balles
def draw_balls():
    """
    Dessine toutes les balles sur l'écran.
    """
    for ball in balls:
        pygame.draw.circle(screen, (0, 0, 0), (ball['x'],ball['y']), 5)




#------Direction test-----------------
left = False
right = False
up = False
down = False

left2 = False
right2 = False
up2 = False
down2 = False

dico_keys = {'player1' :[pygame.K_UP, pygame.K_DOWN, pygame.K_LEFT, pygame.K_RIGHT, pygame.KMOD_SHIFT], 'player2': [pygame.K_w, pygame.K_s, pygame.K_a, pygame.K_d,pygame.K_SPACE]}# player directions dictionary

def spieler(number):
    '''this funtion draw the a player with the image gave in argument'''
    global x_fig, y_fig, left, right, up, down, speed, coord, bg,x_fig2, y_fig2,left2, right2, up2, down2

    # direction test

    keys = pygame.key.get_pressed()

    # ------keys of move----

    if keys[dico_keys['player' + number][0]]:

        for move in range(4):
            #screen.blit(bgs, (0, 0))
            if number == '1':
                screen.blit(fig_oben1[move * 2], (x_fig, y_fig))
                y_fig = max(0, y_fig - speed)
                up = True
            if number == '2':
                screen.blit(fig_oben2[move * 2], (x_fig2, y_fig2))
                y_fig2 = max(0, y_fig2 - speed)
                up2 = True

            down = False
            left = False
            right = False

            down2 = False
            left2 = False
            right2 = False
            update_balls()
            draw_balls()


    elif keys[dico_keys['player' + number][1]]:
        for move in range(4):
            screen.blit(bgs, (0, 0))
            if number == '1':
                screen.blit(fig_unter1[move * 2], (x_fig, y_fig))
                y_fig = min(height, y_fig + speed)
                down = True
            if number == '2':
                screen.blit(fig_unter2[move * 2], (x_fig2, y_fig2))
                y_fig2 = min(height, y_fig2 + speed)
                down2 = True


            up = False
            left = False
            right = False

            up2 = False
            left2 = False
            right2 = False
            update_balls()
            draw_balls()

    elif keys[dico_keys['player' + number][2]]:
        for move in range(4):
            screen.blit(bgs, (0, 0))
            if number == '1':
                screen.blit(fig_links1[move * 2], (x_fig, y_fig))
                x_fig = max(0, x_fig - speed)
                left = True
            elif number == '2':
                screen.blit(fig_links2[move * 2], (x_fig2, y_fig2))
                x_fig2 = max(0, x_fig2 - speed)
                left2 = True

            right = False
            up = False
            down = False
            right2 = False
            up2 = False
            down2 = False
            update_balls()
            draw_balls()

    elif keys[dico_keys['player' + number][3]]:
        for move in range(4):
            screen.blit(bgs, (0, 0))
            if number == '1':
                screen.blit(fig_recht1[move * 2], (x_fig, y_fig))
                x_fig = min(width, x_fig + speed)
                right = True
            elif number == '2':
                screen.blit(fig_recht2[move * 2], (x_fig2, y_fig2))
                x_fig2 = min(width, x_fig2 + speed)
                right2 = True

            up = False
            down = False
            left = False

            up2 = False
            down2 = False
            left2 = False
            update_balls()
            draw_balls()
    else:
        if number == '1':
            screen.blit(fig_dow1, (x_fig, y_fig))
        if number == '2':
            screen.blit(fig_dow2, (x_fig2, y_fig2))
        update_balls()
        draw_balls()


    return x_fig, y_fig, left, right, up, down, x_fig2, y_fig2, left2, right2, up2, down2

#-------collision management----------------
def wall_collision():
    global x_fig, y_fig, left, right, up, down, x_fig2, y_fig2
    # ---------verification of collision
    for (a, b) in coord:
        # wall_rect(a, b)
        if up:
            if wall_rect(a, b).colliderect(player_rect(x_fig,y_fig)):
                'Top colision '
                y_fig = b + 35
            if wall_rect(a, b).colliderect(player_rect(x_fig2, y_fig2)):
                y_fig2 = b + 35

        elif down:
            if wall_rect(a, b).colliderect(player_rect(x_fig,y_fig)):
                'Bottom Collision'
                y_fig = b - 33
            if wall_rect(a, b).colliderect(player_rect(x_fig2, y_fig2)):
                y_fig2 = b - 33
        elif left :
            if wall_rect(a, b).colliderect(player_rect(x_fig,y_fig)):
                'Left Collision'
                x_fig = a + 33
            if wall_rect(a, b).colliderect(player_rect(x_fig2, y_fig2)):
                x_fig2 = a + 33
        elif right:
            if wall_rect(a, b).colliderect(player_rect(x_fig,y_fig)):
                'Left Collision'
                x_fig = a - 33
            if wall_rect(a, b).colliderect(player_rect(x_fig, y_fig)):
                x_fig2 = a - 33


#------------------spielfeld------------------------
# Spielfeld Datei offnen
spielfelder = ["spielfeld1.txt", "spielfeld2.txt", "spielfeld3.txt"]
champ2=0
def spielfeld_datei(f=0):
    with open(spielfelder[f], "r") as f:  # Datei Spielfeld lesen als f und
        feld = f.readlines()  # in der Variable 'feld' speichern. 'feld' ist deswegen eine Liste von aller Element der Datei
    return feld

def draw_spielfeld(feld):
    'Draw the Game field in function of the Binary-text file'
    global x, y, stein_rect_col, coord
    x, y = 0, 0
    screen .blit(bg,(0,0))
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
#----------------Menu Buttons------------------------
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
    global runMenu, runGame, champ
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

#-------------closing function
def closeGame():
    'this funtion close the game'
    pygame.time.Clock().tick(fps)
    pygame.display.update()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            # Game is over
            runGame = False
            sys.exit()
#--------play time------
'''def playtime():
    'this function set and draw the play time'
    second = pygame.time.get_ticks() // 1000
    minute  =pygame.time.get_ticks() // 60000
    minute = 0
    if second >=60:
        second -= 60
        time = str(minute) + ':' + str(second)
    else:
        time = str(minute) + ':' + str(second)
    show_text(screen,time,30, position=(750,60),color= ('white'), police='Warning')'''


#-----------calling on functions-----------------------


#call of the menue
menu()
#------Background music--------------------------
pygame.mixer.music.load("sounds/battle-march-action-loop-6935.mp3")
pygame.mixer.music.set_volume(500)
pygame.mixer.music.play(-1)
#--------------------------------------------------------


# Die Spielschleife(Das Zentrale Element des Spiels)
spielfeld_datei(champ)
bgs = pygame.image.load("bg/bgs"+str(champ)+".png")

def spiel():
    spieler('2')  # plyer 1
    spieler('1')  # plyer 2
 # draw des Spielfeld
draw_spielfeld(spielfeld_datei(champ))
#--------------------main loop-------------------------
while runGame:

    screen.blit(bgs, (0, 0))
    spiel()
    call_bullet(x_fig + 16, y_fig + 16, x_fig2 + 16, y_fig2 + 16)  # call bullet in der middle des spieler
    wall_collision()
    score_bande()  # Score and infos area


    #close the Game
    closeGame()


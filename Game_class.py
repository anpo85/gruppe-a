

import pygame
import sys



pygame.init()

#screen details
width = 1500
height = 800
screen = pygame.display.set_mode((width, height))# Game screen


#image player
p_top = pygame.image.load('f1/dw1.png')
p_down  = pygame.image.load('f2/dw1.png')

up,up2= False,False
down, down2 = False, False
left, left2 = False, False
right, right2 = False, False

class Player:

    #constructor
    def __init__(self,image,posx,posy):
        self.image = image
        self.posx = posx
        self.posy = posy

    def draw(self, screen):
        screen.blit(self.image, (self.posx,self.posy))
        pygame.display.update()



class Player1(Player):
    def move(self):
        'manage the move of the player'
        global up, down, left, right

        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            self.posy = max(32, self.posy - 10)
            up = True
            down = False
            left = False
            right = False

        elif keys[pygame.K_s]:
            self.posy = min(height-32, self.posy + 10)
            down = True
            up = False
            right = False
            left = False

        elif keys[pygame.K_a]:
            self.posx = max(32, self.posx - 10)
            left = True
            right = False
            up = False
            down = False

        elif keys[pygame.K_d]:
            self.posx = min(width-32, self.posx + 10)
            right = True
            left = False
            up = False
            down = False
        #self.shoot()

    def rect_coll(self,x, y, coul=(0, 0, 255, 0)):
        rect_player = pygame.draw.rect(surface, coul, (x, y, 32, 32))
        return rect_player

    def wall_coll_rect(self):
        'draw wall collision rectangles'
        global coord, up, down, left, right
        for (a, b) in coord:
            if self.rect_coll(a, b).colliderect(self.rect_coll(self.posx, self.posy)):

                if up: # key up pressed
                    self.posy = self.posy + 10# collision with the head
                    #other keys pressed at the same time
                    if down:  # key down pressed
                        self.posy = 0
                    if left:  # key left pressed
                        self.posx = self.posx + 10
                    if right:  # key right pressed
                        self.posx = self.posx - 10

                if down:# key down pressed
                    self.posy =  self.posy - 10
                    if up:  # key up pressed
                        self.posy = self.posy + 10
                    if left:  # key left pressed
                        self.posx = self.posx + 10
                    if right:  # key right pressed
                        self.posx = self.posx - 10

                if left:# key left pressed
                    self.posx = self.posx + 10
                    if up:  # key up pressed
                        self.posy = self.posy + 10  # collision with the head
                    elif down:  # key down pressed
                        self.posy = self.posy - 10
                    elif right:  # key right pressed
                        self.posx = self.posx - 10

                if right: # key right pressed
                    self.posx = self.posx - 10
                    if up:  # key up pressed
                        self.posy = self.posy + 10  # collision with the head
                    elif down:  # key down pressed
                        self.posy = self.posy - 10
                    elif left:  # key left pressed
                        self.posx = self.posx + 10



class Player2(Player):
    def move(self):
        'manage the move of the player'
        global up2, down2, left2, right2

        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            self.posy = max(32, self.posy - 10)
            up2 = True
            down2 = False
            left2 = False
            right2 = False


        elif keys[pygame.K_DOWN]:
            self.posy = min(height-32, self.posy + 10)
            down2 = True
            up2 = False
            right2 = False
            left2 = False


        elif keys[pygame.K_LEFT]:
            self.posx = max(32, self.posx - 10)
            left2 = True
            right2 = False
            up2 = False
            down2 = False

        elif keys[pygame.K_RIGHT]:
            self.posx = min(width-32, self.posx + 10)
            right2 = True
            left2 = False
            up2 = False
            down2 = False
        #self.shoot2()
    def rect_coll(self,x, y, coul=(0, 0, 255, 0)):
        rect_player = pygame.draw.rect(surface,coul, (x, y, 30, 30))
        return rect_player

    def wall_coll_rect(self):
        'draw wall collision rectangles'
        global coord, up2, down2, left2, right2
        for (a, b) in coord:
            if self.rect_coll(a, b).colliderect(self.rect_coll(self.posx, self.posy)):
                self.rect_coll(a, b, coul=(255, 0, 0, 0))

                if up2: # key up pressed
                    self.posy = self.posy + 10# collision with the head
                    #other keys pressed at the same time


                if down2:# key down pressed
                    self.posy =  self.posy - 10
                    print(up2, down2, left2, right2)


                if left2:# key left pressed
                    self.posx = self.posx + 10


                if right2: # key right pressed
                    self.posx = self.posx - 10







class Ball:
    def __init__(self, player):
        self.player = player

    def bal_move(self,dx, dy, x, y):
        'xm, ym, move coordinate, dx, dy: move direction'
        speed = 10
        if self.player ==1:
            balls.append({'x': x, 'y': y, 'dx': speed * dx, 'dy': speed * dy})
        if self.player ==2:
            balls2.append({'x': x, 'y': y, 'dx': speed * dx, 'dy': speed * dy})

    def call_ball(self,a, b, x, y):
        'the ball move toward (a,b)'
        self.bal_move(a, b, x, y)

    def update_balls(self):
        """
        Update all the positon of the ball
        """
        global balls, balls2, coord

        p2_rect = p2.rect_coll(p2.posx, p2.posy)
        p1_rect = p1.rect_coll(p1.posx, p1.posy)

        if self.player ==1:
            for ball in balls[:] :  # Copie pour éviter des conflits lors de la suppression
                ball["x"] += ball["dx"]
                ball["y"] += ball["dy"]

                # check the collision
                balle_rect1 = pygame.Rect(ball["x"] - 5, ball["y"] - 5, 10, 10)  # Rectangle de la balle
                for (a, b) in coord:
                    mur_rect = p1.rect_coll(a, b)  # Rectangle du mur

                    if mur_rect.colliderect(balle_rect1) or balle_rect1.colliderect(p2_rect):
                        balls.remove(ball)  # Delete the ball 1 if it colide with a wall
                        break

        if self.player ==2:
            for ball2 in balls2[:]:  # Copie pour éviter des conflits lors de la suppression
                ball2["x"] += ball2["dx"]
                ball2["y"] += ball2["dy"]

                #check the collision with the wall
                balle_rect2 = pygame.Rect(ball2["x"] - 5, ball2["y"] - 5, 10, 10)  # Rectangle de la balle
                for (a, b) in coord:
                    mur_rect = p1.rect_coll(a, b)  # Rectangle du mur
                    if mur_rect.colliderect(balle_rect2) or balle_rect2.colliderect(p1_rect):
                        balls2.remove(ball2)  # Delete the ball 2 if it colide with a wall
                        break



    def draw_ball(self):
        if self.player ==1:
            for ball in balls:
                pygame.draw.circle(screen, (0, 0, 0), (ball['x'], ball['y']), 5)  # ball drawing
        if self.player ==2:
            for ball2 in balls2:
                pygame.draw.circle(screen, (0, 0, 0), (ball2['x'], ball2['y']), 5)  # ball drawing

    def shoot(self,x,y):#

        global balls

        keys = pygame.key.get_pressed()
        if self.player ==1:
            if keys[pygame.K_SPACE]:
                if up:
                    self.call_ball(0,-1,x+16,y+16)
                if down:
                    self.call_ball(0, 1,x + 16,y + 16)
                if left:
                    self.call_ball(-1, 0, x + 16,y + 16)
                if right:
                    self.call_ball(1, 0, x + 16, y + 16)
        elif self.player ==2:
            if keys[pygame.K_KP0]:
                if up2:
                    self.call_ball(0, -1, x + 16, y + 16)
                    print('ball up')
                if down2:
                    self.call_ball(0, 1, x + 16, y + 16)
                    print('ball down')
                if left2:
                    self.call_ball(-1, 0, x + 16, y + 16)
                    print('ball left')
                if right2:
                    self.call_ball(1, 0, x + 16, y + 16)
                    print('ball right')


surface = pygame.Surface((width, height), pygame.SRCALPHA) # manage the transparency of rectangle of collision


balls = []# ball contener
balls2 = []# ball contener








#------------------spielfeld------------------------
# Spielfeld Datei offnen
spielfelder = ["spielfeld1.txt", "spielfeld2.txt", "spielfeld3.txt"]
champ2=0
bg = pygame.image.load('bg/bg.png')
stein = pygame.image.load('brick/bric20.png')
def spielfeld_datei(f=0):
    with open(spielfelder[f], "r") as f:  # Datei Spielfeld lesen als f und
        feld = f.readlines()  # in der Variable 'feld' speichern. 'feld' ist deswegen eine Liste von aller Element der Datei
    return feld

coord = set()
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



#
menu_image = pygame.image.load("menu/menu.jpg")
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

#title of the game
def show_text(objekt, text='GUERILLA',size=120, color =('#EDDF0E'), position=(750, 250), police ='Arial'):
    'this function simplfy the drawing of tex on screen'
    global menu_image
    game_name =text
    police_local = pygame.font.SysFont(police, size)
    text_surface = police_local.render(game_name, True, color)

    text_rect = text_surface.get_rect()
    objekt.blit(text_surface, text_surface.get_rect(center = position))
menu()


#intances of classes
p1 = Player1(p_top,80,300)#player 1
p2 = Player2(p_down,500,500)# player 2
b1 = Ball(1)
b2 = Ball(2)



bgs = pygame.image.load("bg/bgs"+str(champ)+".png")# created image of the playground ---alternativ solution

while runGame:
    draw_spielfeld(spielfeld_datei(champ))  # play ground
    #screen.blit(bgs, (0, 0))  # ------alternative solution-------------------------
    #collision
    p1.wall_coll_rect()
    p2.wall_coll_rect()

    #p1.draw(screen)
    p1.move()
    p1.draw(screen)
    p2.move()
    p2.draw(screen)



    #ball management functions


    b1.shoot(p1.posx,p1.posy)
    b1.draw_ball()
    b1.update_balls()
    #player 2
    b2.shoot(p2.posx, p2.posy)
    b2.draw_ball()
    b2.update_balls()





    pygame.display.update()
    pygame.time.Clock().tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            runGame = False
            sys.exit()
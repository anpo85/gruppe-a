import pygame
import sys




pygame.init()

#screen details
width = 1500
height = 800
screen = pygame.display.set_mode((width, height))# Game screen
surface = pygame.Surface((width, height), pygame.SRCALPHA)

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

    def move(self,p_num,wall):
        'manage the move of the player'
        global up, down, left, right,up2, down2, left2, right2

        keys = pygame.key.get_pressed()
        if p_num == 1:
            if keys[pygame.K_w]:
                self.posy = max(32, self.posy - 10)
                self.directy = -1
                self.directx = 0
                up = True
                down = False


            if keys[pygame.K_s]:
                self.posy = min(height-32, self.posy + 10)
                self.directy = 1
                self.directx = 0
                down = True
                up = False

            if keys[pygame.K_a]:
                self.posx = max(32, self.posx - 10)
                self.directy = 0
                self.directx = -1
                left = True
                right = False

            if keys[pygame.K_d]:
                self.posx = min(width-32, self.posx + 10)
                self.directy = 0
                self.directx = 1
                right = True
                left = False



        if p_num == 2:
            if keys[pygame.K_UP]:
                self.posy = max(32, self.posy - 10)
                self.directy = -1
                self.directx = 0
                up2 = True
                down2 = False
                if up and self.rect_coll(surface, self.posx, self.posy).colliderect(wall):
                    self.posy +=0

            if keys[pygame.K_DOWN]:
                self.posy = min(height-32, self.posy + 10)
                self.directy = 1
                self.directx = 0
                down2 = True
                up2 = False
                if down and self.rect_coll(surface, self.posx, self.posy).colliderect(wall):
                    self.posy +=0

            if keys[pygame.K_LEFT]:
                self.posx = max(32, self.posx - 10)
                self.directy = 0
                self.directx = -1
                left2 = True
                right2 = False
                if left and self.rect_coll(surface, self.posx, self.posy).colliderect(wall):
                    self.posx +=0

            if keys[pygame.K_RIGHT]:
                self.posx = min(width-32, self.posx + 10)
                self.directy = 0
                self.directx = 1
                right2 = True
                left2 = False
                if right and self.rect_coll(surface, self.posx, self.posy).colliderect(wall):
                    self.posx +=0

    def rect_coll(self, surface,x,y):
       return pygame.draw.rect(surface,(0,0,255,0),(x,y,32,32))




balls = []# ball contener
directy = 0
directx = 0
class Bullet:

    def __init__(self,balls,posx,posy):
        self.balls = balls
        self.x_b = posx
        self.y_b = posy

    def bal_move(self,dx,dy):
        'xm, ym, move coordinate, dx, dy: move direction'
        speed = 5
        balls.append({'x':self.x_b,'y':self.y_b, 'dx':speed* dx, 'dy':speed* dy})

    def call_ball(self,a,b):
        'the ball move toward (x,y)'
        self.bal_move(directx,directy)

    def update_ball(self):
        """
            Update all the positon of the ball
            """
        for ball in self.balls[:]:  # Copie pour éviter des conflits lors de la suppression
            ball["x"] += ball["dx"]
            ball["y"] += ball["dy"]
            # check if the ball is out of screen
            if ball["x"] < 0 or ball["x"] > width or ball["y"] < 0 or ball["y"] > height:
                self.balls.remove(ball)
                continue

    def draw_ball(self):
        for ball in balls:
            pygame.draw.circle(screen, (0, 0, 0), (ball['x'],ball['y']), 5)  # ball drawing

def shoot():
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            'shoot of player 1'
            b1.draw_ball()
            b1.update_ball()
        if keys[pygame.K_KP0]:
            'shoot of player 2'
            b2.draw_ball()
            b2.update_ball()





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

def wall_coll_rect():
    'draw wall collision rectangles'
    global coord
    for (a,b) in coord:
        pygame.draw.rect(screen,(0,0,255),(a,b,32,32))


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
p1 = Player(p_top,100,300)#player 1
p2 = Player(p_down,500,500)# player 2

b1 = Bullet([],p1.posx,p1.posy)
b2 = Bullet([],p2.posx,p2.posy)

draw_spielfeld(spielfeld_datei(champ))# play ground
bgs = pygame.image.load("bg/bgs"+str(champ)+".png")# created image of the playground
while runGame:

    wall_coll_rect()

    p1.rect_coll(screen,p1.posx,p1.posy)
    p1.draw(screen)
    p1.move(1,wall_coll_rect())
    b1.call_ball(p1.posx, p1.posy)

    p2.rect_coll(screen, p2.posx, p2.posy)
    p2.draw(screen)
    p2.move(2,wall_coll_rect())
    b2.call_ball(p2.posx, p2.posy)



    shoot()
    screen.blit(bgs, (0, 0))
    #pygame.display.update()
    pygame.time.Clock().tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            runGame = False
            sys.exit()
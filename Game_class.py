from random import randint, randrange

import pygame
import sys
import random

pygame.init()
from pygame import  mixer


#player's blood initialisieren
font = pygame.font.SysFont('Arial', 30)  # Police text
white = (255, 255, 255)
rot = (255, 0, 0)
blau = (0,0,255)



# Screen details
width = 1500
height = 800
screen = pygame.display.set_mode((width, height))  # Game screen
pygame.display.toggle_fullscreen()

# Images for the players
p_top = pygame.image.load('f1/dw1.png')
p_down = pygame.image.load('f2/dw1.png')

#songs
pygame.mixer.set_num_channels(2)  # Zwei Kanäle: 0 für Musik, 1 für Soundeffekte
sound_channel = pygame.mixer.Channel(1)  # Kanal 1 für Soundeffekte

songs=["sounds/battle-march-action-loop-6935.mp3","sounds/action-loop-e-90-bpm-brvhrtz-233462.mp3","sounds/sport-epic-race-loop-edit-234478.mp3","sounds/dramatic-reveal-21469.mp3","sounds/select-sound-thing-100628.mp3","sounds/epic-hybrid-logo-157092.mp3","sounds/bg-combat-77294.mp3","sounds/cute-level-up-3-189853.mp3","sounds/impact-152508.mp3", "sounds/gun-shot-1-176892.mp3", "sounds/impact-258054.mp3", "sounds/score-main-menu-40317.mp3"]
def play_song(index):
    mixer.music.load(songs[index])
    pygame.mixer.music.set_volume(100000)
    mixer.music.play(-1)

def play_sound(sound_file):
    """Plays a sound effect on a specific channel."""
    sound_effect = pygame.mixer.Sound(sound_file)  # Load the sound file
    sound_channel.play(sound_effect)             # Play the sound on the given channel
    pygame.mixer.music.set_volume(500000)

# Variables for player movements
up, up2 = False, False
down, down2 = False, False
left, left2 = False, False
right, right2 = False, False

max_life = 6

class Player:
    # Constructor
    def __init__(self, image, posx, posy,life =100):
        self.image = image
        self.posx = posx
        self.posy = posy
        self.life = life
        self.is_immobilized = False #if the player is immobilized
        self.statut_timer = 0




    # Draw the player on the screen
    def draw(self, screen):
        screen.blit(self.image, (self.posx, self.posy))
        #pygame.display.update()

    def increase_life(self):
        """pull up player life"""
        if self.life < 100:
            self.life += 5

    def update(self):
        """update player"""
        if self.is_immobilized:
            if self.statut_timer > 0:
                self.statut_timer -= 1
            else:
                self.is_immobilized = False

# Player 1 class extending the Player class
class Player1(Player):

    def move(self):
        """Manages the movement of Player 1"""
        global up, down, left, right
        if self.is_immobilized:
            return

        keys = pygame.key.get_pressed()  # Get keys pressed by the player

        # Movement logic
        if keys[pygame.K_w]:
            self.posy = max(32, self.posy - 10)  # Move up
            up, down, left, right = True, False, False, False
        elif keys[pygame.K_s]:
            self.posy = min(height - 32, self.posy + 10)  # Move down
            down, up, right, left = True, False, False, False
        elif keys[pygame.K_a]:
            self.posx = max(32, self.posx - 10)  # Move left
            left, right, up, down = True, False, False, False
        elif keys[pygame.K_d]:
            self.posx = min(width+100 - 32, self.posx + 10)  # Move right
            right, left, up, down = True, False, False, False

    def rect_coll(self, x, y):
        """Create a rectangle for collision detection"""
        rect_player = pygame.Rect(x, y, 32, 32)
        return rect_player

    def wall_coll_rect(self):
        """Manages collision detection between the player and walls"""
        global coord, up, down, left, right
        for (a, b) in coord:
            if self.rect_coll(a, b).colliderect(self.rect_coll(self.posx, self.posy)):
                # Collision resolution logic based on movement direction
                if up:
                    self.posy += 10
                if down:
                    self.posy -= 10
                if left:
                    self.posx += 10
                if right:
                    self.posx -= 10


# Player 2 class extending the Player class
class Player2(Player):

    def move(self):
        """Manages the movement of Player 2"""
        global up2, down2, left2, right2
        if self.is_immobilized:
            return

        keys = pygame.key.get_pressed()  # Get keys pressed by the player

        # Movement logic
        if keys[pygame.K_UP]:
            self.posy = max(32, self.posy - 10)  # Move up
            up2, down2, left2, right2 = True, False, False, False
        elif keys[pygame.K_DOWN]:
            self.posy = min(height - 32, self.posy + 10)  # Move down
            down2, up2, right2, left2 = True, False, False, False
        elif keys[pygame.K_LEFT]:
            self.posx = max(32, self.posx - 10)  # Move left
            left2, right2, up2, down2 = True, False, False, False
        elif keys[pygame.K_RIGHT]:
            self.posx = min(width+80 - 32, self.posx + 10)  # Move right
            right2, left2, up2, down2 = True, False, False, False

    def rect_coll(self, x, y, coul=(0, 0, 255, 0)):
        """Create a rectangle for collision detection"""
        rect_player = pygame.draw.rect(surface, coul, (x, y, 29, 29))
        return rect_player

    def wall_coll_rect(self):
        """Manages collision detection between Player 2 and walls"""
        global coord, up2, down2, left2, right2
        for (a, b) in coord:
            if self.rect_coll(a, b).colliderect(self.rect_coll(self.posx, self.posy)):
                self.rect_coll(a, b, coul=(255, 0, 0, 0))
                # Collision resolution logic based on movement direction
                if up2:
                    self.posy += 10
                if down2:
                    self.posy -= 10
                if left2:
                    self.posx += 10
                if right2:
                    self.posx -= 10

#variable plyer touch
p1touched = False
p2touched = False

# Ball class
class Ball:
    def __init__(self, player):
        self.player = player

    def bal_move(self, dx, dy, x, y):
        """Move the ball in the specified direction"""
        speed = 45
        if self.player == 1:
            balls.append({'x': x, 'y': y, 'dx': speed * dx, 'dy': speed * dy})
        elif self.player == 2:
            balls2.append({'x': x, 'y': y, 'dx': speed * dx, 'dy': speed * dy})

    def call_ball(self, a, b, x, y):
        """Call a ball and move it towards the target"""
        self.bal_move(a, b, x, y)

    def update_balls(self):
        """Update the position of all balls"""
        global balls, balls2, coord, p1touched, p2touched

        p2_rect = p2.rect_coll(p2.posx, p2.posy)
        p1_rect = p1.rect_coll(p1.posx, p1.posy)



        # Ball collision handling for Player 1
        if self.player == 1:
            for ball in balls[:]:
                ball["x"] += ball["dx"]
                ball["y"] += ball["dy"]

                balle_rect1 = pygame.Rect(ball["x"] - 5, ball["y"] - 5, 10, 10)
                if balle_rect1.colliderect(p2_rect):
                    play_sound('sound/gun/gun1.wav')
                    p2touched = True  # if the ball touch the 1e player
                    balls.remove(ball)
                for (a, b) in coord:
                    mur_rect = p1.rect_coll(a, b)
                    if mur_rect.colliderect(balle_rect1) :
                        play_sound('sound/gun/spear_trap.wav')
                        balls.remove(ball)
                        break

        # Ball collision handling for Player 2
        elif self.player == 2:
            for ball2 in balls2[:]:
                #print(touch1)
                ball2["x"] += ball2["dx"]
                ball2["y"] += ball2["dy"]
                balle_rect2 = pygame.Rect(ball2["x"] - 5, ball2["y"] - 5, 10, 10)
                if balle_rect2.colliderect(p1_rect):
                    play_sound('sound/gun/gun1.wav')
                    p1touched = True  # if the ball touch the 1e player
                    balls2.remove(ball2)
                for (a, b) in coord:
                    mur_rect = p1.rect_coll(a, b)
                    if mur_rect.colliderect(balle_rect2) : #if the ball hit the wall
                        play_sound('sound/gun/spear_trap.wav')
                        balls2.remove(ball2)
                        break


    def draw_ball(self):
        """Draw the balls on the screen"""
        play_sound(songs[9])
        if self.player == 1:
            for ball in balls:
                pygame.draw.circle(screen, (0, 0, 0), (ball['x'], ball['y']), 5)
        if self.player == 2:
            for ball2 in balls2:
                pygame.draw.circle(screen, (0, 0, 0), (ball2['x'], ball2['y']), 5)

    def shoot(self, x, y):
        """Manage shooting the ball"""
        global balls
        keys = pygame.key.get_pressed()
        if self.player == 1:
            if keys[pygame.K_g]:
                play_sound('sound/gun/gun6.wav')
                if up:
                    self.call_ball(0, -1, x + 16, y + 16)
                if down:
                    self.call_ball(0, 1, x + 16, y + 16)
                if left:
                    self.call_ball(-1, 0, x + 16, y + 16)
                if right:
                    self.call_ball(1, 0, x + 16, y + 16)
            # else:
            #     play_song(0)
        elif self.player == 2:
            if keys[pygame.K_KP0]:
                play_sound('sound/gun/gun5.wav')
                if up2:
                    self.call_ball(0, -1, x + 16, y + 16)
                if down2:
                    self.call_ball(0, 1, x + 16, y + 16)
                if left2:
                    self.call_ball(-1, 0, x + 16, y + 16)
                if right2:
                    self.call_ball(1, 0, x + 16, y + 16)

surface = pygame.Surface((width, height), pygame.SRCALPHA)  # Manage transparency for collision rectangles

balls = []  # Ball container for Player 1
balls2 = []  # Ball container for Player 2

#bonus image
bonus_image =[pygame.image.load("bonus/apple.png"),pygame.image.load("bonus/banana.png"),pygame.image.load("bonus/cherry.png"),pygame.image.load("bonus/strawberry.png")]
#class Bonus
class Bonus:
    global coord2
    """CONSTRUCTOR"""
    def __init__(self):

        self.image = random.choice(bonus_image) #image
        self.rect = None #rectangle is None
        self.positions =coord2 #methode for the position for the bonus
        self.active = False   #say if bonus is activate
        self.last_collect_time = pygame.time.get_ticks()
        self.bonus_delay = random.randint(30,200)   # appear for the bonus

    def apply_effekt(self, player):
        """apply bonus effekt to the player"""
        effekt = random.choice(['life', 'immobilisation'])

        if effekt == 'life':
            player.increase_life()

        elif effekt == 'immobilisation':
            player.is_immobilized = True
            player.statut_timer = 50

        self.last_collect_time = pygame.time.get_ticks()
        self.bonus_delay = random.randint(30, 200)
        self.active = False   #bonus desactivate after collect

    def update(self):
        """appear for bonus"""
        current_time = pygame.time.get_ticks()
        if not  self.active:
            if current_time >= (self.last_collect_time + self.bonus_delay):
                self.repositions()
                self.active = True

    def repositions(self):
        if self.positions: #überpruft ob the position list nicht leer ist
            position_bonus = random.choice(list(self.positions)) #choice the position
            self.rect = self.image.get_rect(topleft=position_bonus) #create a rectangle for the colllision in this position

    def draw(self, screen):
        if self.rect:
            screen.blit(self.image, self.rect) #bezeichnet das bonus in der position

    def check_collision(self,player):
        """pruft ob der spieler den bonus nimmt"""
        if self.rect and player.rect_coll(player.posx, player.posy).colliderect(self.rect):
            print(f"{player} collect the bonus")
            self.apply_effekt(player)
            self.collect()

    def collect(self):
        """delete bonus after  collect."""
        self.rect = None

# The remaining code handles loading the field, menu, and game

def life():
    global p1touched, p2touched

    if p1touched:
        p1.life -= 5
        play_sound(songs[10])

        if p1.life == 0:
            play_sound(songs[11])
            pygame.time.delay(1500)

    if p2touched:
        p2.life -= 5
        play_sound(songs[10])

        if p1.life == 0:
            play_sound(songs[11])
            pygame.time.delay(1000)

    #return print(p1.life,p2.life)

#BLOOD
def draw_lives():


    # berechnung dee vertikale position
    y_offset = height - 40      # Text position

    # zeigt das leben in textform
    life_text_p1 = font.render(f'Player 1 Life: {p1.life}', True, white)
    life_text_p2 = font.render(f'Player 2 Life: {p2.life}', True, white)
    screen.blit(life_text_p1, (50, y_offset - 30))           # Text Player 1
    screen.blit(life_text_p2, (width - 300, y_offset - 30))  # Text Player 2

    # lebensbalken erstellen
    #  Player 1

    pygame.draw.rect(screen, rot, (50, y_offset, p1.life * 2, 20))

    # player 2

    pygame.draw.rect(screen, blau, (width - 300, y_offset, p2.life * 2, 20))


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
coord2 = set()
def draw_spielfeld(feld):
    'Draw the Game field in function of the Binary-text file'
    #play_song(0)
    global coord, coord2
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
                coord2.add((x,y))
                x += stein.get_width()
        x = 0
        y += stein.get_height()
    return coord, coord2  # return the positions of Blocks



#--------Menu-----------------
runMenu = True
runMenuend = True
runGame = False
runG =True
runtuto = False
champ =0

menu_image = pygame.image.load("menu/menue0.png")
menu_end = pygame.image.load("menu/menue0.png")
im_felder=[pygame.image.load("federview/feld1.png"),pygame.image.load("federview/feld2.png"),pygame.image.load("federview/feld3.png")]
view_felder = [pygame.transform.scale(im_felder[0], (200,146)),pygame.transform.scale(im_felder[1], (200,146)),pygame.transform.scale(im_felder[2], (200,146))]
def menu():
    'this function manage the menu'
    global runMenu, runGame, champ, runG, runtuto, nom_p1, nom_p2

    play_song(1)
    while runMenu:
        # Printing of text
        show_text(menu_image, 'GUERILLA', size=145, color=(104, 224, 87), position=(872, 100))  # Title

        pos = pygame.mouse.get_pos()  # Mouse position
        keys = pygame.key.get_pressed()
        screen.blit(menu_image, (0, 0))

        # Buttons for the choice of the field
        bout1 = pygame.draw.rect(screen, ('dark green'), (50, 500, 150, 50))
        bout2 = pygame.draw.rect(screen, ('dark violet'), (50, 600, 150, 50))
        bout3 = pygame.draw.rect(screen, ('#DED10D'), (50, 700, 150, 50))
        bout_tuto = pygame.draw.rect(screen, ('dark grey'), (50, 800, 150, 50))
        bout_exit = pygame.draw.rect(screen, (245, 0, 0), (1400, 700, 150, 50))

        # Text on Buttons
        show_text(objekt=screen, text='Spielfeld 1', size=20, position=(120, 530), color='white')  # Text1
        show_text(objekt=screen, text='Spielfeld 2', size=20, position=(120, 630), color='white')  # Text2
        show_text(objekt=screen, text='Spielfeld 3', size=20, position=(120, 730), color='white')  # Text3
        show_text(objekt=screen, text='Tutorial', size=20, position=(120, 830), color='white')  # Text4
        show_text(objekt=screen, text='Exit', size=20, position=(1470, 730), color='white')  # Text5

        if bout1.collidepoint(pos):
            pygame.draw.rect(screen, ('green'), (50, 500, 150, 50))
            screen.blit(view_felder[0], (pos[0],pos[1]-150))
            show_text(objekt=screen, text='Spielfeld 1', size=20, position=(120, 530), color='white')

            if pygame.mouse.get_pressed()[0] == 1:
                play_song(7)
                pygame.time.delay(500)
                champ = 0
                ask_for_names()  # Demander les noms
                runMenu = False
                runG, runGame = True, True

        if bout2.collidepoint(pos):
            pygame.draw.rect(screen, ('violet'), (50, 600, 150, 50))
            screen.blit(view_felder[1], (pos[0], pos[1] - 150))
            show_text(objekt=screen, text='Spielfeld 2', size=20, position=(120, 630), color='white')

            if pygame.mouse.get_pressed()[0] == 1:
                play_song(7)
                pygame.time.delay(500)
                champ = 1
                ask_for_names()  # Demander les noms
                runMenu = False
                runG, runGame = True, True

        if bout3.collidepoint(pos):
            pygame.draw.rect(screen, ('#FFF00F'), (50, 700, 150, 50))
            screen.blit(view_felder[2], (pos[0], pos[1] - 150))
            show_text(objekt=screen, text='Spielfeld 3', size=20, position=(120, 730), color='white')

            if pygame.mouse.get_pressed()[0] == 1:
                play_song(7)
                pygame.time.delay(500)
                champ = 2
                ask_for_names()  # Demander les noms
                runMenu = False
                runG, runGame = True, True

        if bout_tuto.collidepoint(pos):
            pygame.draw.rect(screen, ('grey'), (50, 800, 150, 50))
            show_text(objekt=screen, text='Tutorial', size=20, position=(120, 830), color='white')
            if pygame.mouse.get_pressed()[0] == 1:
                play_song(7)
                pygame.time.delay(500)
                runG, runGame, runtuto = False, False, True
                tutorial()
                play_song(1)

        if bout_exit.collidepoint(pos):
            pygame.draw.rect(screen, ('red'), (1400, 700, 150, 50))
            show_text(objekt=screen, text='Exit', size=20, position=(1470, 730), color='white')

            if pygame.mouse.get_pressed()[0] == 1:
                play_song(5)
                pygame.time.delay(700)
                pygame.mixer.music.set_volume(10)
                sys.exit()

        pygame.display.update()
        quitGame()
nom_p1, nom_p2 = "", ""
def ask_for_names():
    """
    This function retrieves player names from the keyboard and stores them in global variables.
    """
    global nom_p1, nom_p2

    active_player = 1
    input_box = pygame.Rect(600, 400, 300, 50)
    font = pygame.font.Font(None, 36)
    color_active = pygame.Color('blue')
    color_inactive = pygame.Color('grey')
    color = color_inactive
    play_song(1)
    if nom_p1 ==''and nom_p2 =='':
        typing = True
    else: typing = False
    while typing:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:  # Appui sur Entrée
                    if active_player == 1:
                        active_player = 2
                    else:
                        typing = False
                elif event.key == pygame.K_BACKSPACE:  # Supprimer un caractère
                    if active_player == 1:
                        nom_p1 = nom_p1[:-1]
                    else:
                        nom_p2 = nom_p2[:-1]
                else:
                    if active_player == 1:
                        nom_p1 += event.unicode
                    else:
                        nom_p2 += event.unicode
        # Afficher l'écran de saisie
        screen.blit(tuto_image,(0,0))  # Fond sombre
        pygame.draw.rect(screen, color, input_box, 5)

        if active_player == 1:
            text_surface = font.render(f"Player 1: {nom_p1}", True, pygame.Color('white'))
        else:
            text_surface = font.render(f"Player 2: {nom_p2}", True, pygame.Color('white'))

        screen.blit(text_surface, (input_box.x + 5, input_box.y + 5))
        input_box.w = max(300, text_surface.get_width() + 10)

        pygame.display.flip()
    return nom_p1, nom_p2


tuto_image= pygame.image.load("img.png")

def tutorial():
    'Informations about the Keys used for the Game'
    global runtuto, runMenu, nom_p1, nom_p2

    play_song(2)
    pygame.mixer.music.set_volume(1000)
    while runtuto:
        pos = pygame.mouse.get_pos()
        screen.blit(tuto_image, (0, 0))
        bout_back = pygame.draw.rect(screen, ((50,50,50)), (1400, 800, 150, 50))
        show_text(objekt=screen, text='Back', size=20, position=(1470, 830), color='white')
        pygame.draw.rect(screen, ('dark grey'), (300, 150, 500, 700))#cardre 1

        pygame.draw.rect(screen, ('dark grey'), (850, 150, 500, 700))  # cardre 2
        if nom_p1 =='' :
            show_text(objekt=screen, text='PLAYER 1:', size=50, position=(1100, 210), color='white')
        else:show_text(objekt=screen, text=nom_p1, size=50, position=(1100, 210), color='white')
        show_text(objekt=screen, text='Up: "key up"', size=30, position=(990, 350), color='white')
        show_text(objekt=screen, text='Down: "Key down"', size=30, position=(1000, 450), color='white')
        show_text(objekt=screen, text='Left: "Key Left"', size=30, position=(1000, 550), color='white')
        show_text(objekt=screen, text='Rigth: "Key Rigth"', size=30, position=(1000, 650), color='white')
        show_text(objekt=screen, text='Shoot: "0 Pavnum"', size=30, position=(1030, 750), color='white')

        if nom_p2 =='' :
            show_text(objekt=screen, text='PLAYER 2: ', size=50, position=(500, 210), color='white')
        else:show_text(objekt=screen, text=nom_p2, size=50, position=(500, 210), color='white')
        show_text(objekt=screen, text='Up: "W"', size=30,position=(400, 350), color='white')
        show_text(objekt=screen, text='Down: "S"', size=30,position=(400, 450), color='white')
        show_text(objekt=screen, text='Left: "D"', size=30,position=(400, 550), color='white')
        show_text(objekt=screen, text='Right: "A"', size=30,position=(400, 650), color='white')
        show_text(objekt=screen, text='Shoot: "G"', size=30,position=(430, 750), color='white')

        if bout_back.collidepoint(pos):
            pygame.draw.rect(screen, ('dark grey'), (1400, 800, 150, 50))
            show_text(objekt =screen, text='Back',size = 20, position=(1470, 830), color='white')

            if pygame.mouse.get_pressed()[0] == 1:
                play_song(5)
                pygame.time.delay(100)
                pygame.mixer.music.set_volume(10)
                runtuto = False
        #pygame.mixer_music.stop()
        pygame.display.update()
        quitGame()

#Endmenu_image= pygame.image.load("endmenue/menueend0.png")
def menu_end():
    'this function manage the menu'
    global runMenu, runGame, champ, runG

    play_song(2)
    while runMenuend:
        'manage the menu after the game ends'

        screen.blit(tuto_image, (0, 0))
        # prinnting of text
        show_text(screen, 'WINNER', position=(880, 500), color='green')  # Winner
        show_text(screen, winner_test(), position=(880, 670),
                  color=('#FFF611'))  # Winner
        # show_text(screen, 'Noch mal Spielen?',position=(750, 500), color='green')   # question
        #pygame.display.update()
        pos = pygame.mouse.get_pos()  # return the mouse position
        keys = pygame.key.get_pressed()

        #Buttons for the Choice of the field
        bout1 = pygame.draw.rect(screen, ('dark green'), (400, 400, 150, 50))
        bout2 = pygame.draw.rect(screen, ('dark red'), (1200, 400, 150, 50))


        #Texte on Button
        show_text(objekt =screen, text ='Replay',size = 30, position=(470, 430), color='white') #text1
        show_text(objekt =screen, text='Exit',size = 30, position=(1270, 430), color='white') #text2


        if bout1.collidepoint(pos):

            pygame.draw.rect(screen, ('green'), (400, 400, 150, 50))
            show_text(objekt =screen, text ='Replay',size = 30, position=(470, 430), color='white') #text1

            if pygame.mouse.get_pressed()[0] == 1:
                play_song(7)
                pygame.time.delay(500)
                runMenu = True
                #blood()
                reset()
                return runMenu
        if bout2.collidepoint(pos):
            pygame.draw.rect(screen, ('red'), (1200, 400, 150, 50))
            show_text(objekt =screen, text='Exit',size = 30, position=(1270, 430), color='white')# text2

            if pygame.mouse.get_pressed()[0] == 1:
                play_song(5)
                pygame.time.delay(500)
                sys.exit()

        pygame.display.update()
        quitGame()

def quitGame():
    # close the game
    key = pygame.key.get_pressed()
    if key[pygame.K_ESCAPE]:
        sys.exit()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            # Game is over
            sys.exit()

def winner_test():
    'look for the winner'
    global runGame, nom_p1, nom_p2
    runGame = True
    winner =''
    if p1.life <=0:
        winner = nom_p1
        runGame = False
    if p2.life <=0:
        winner =  nom_p2
        runGame = False
    return winner
#title of the game

font_path = "police/Super Cartoon.ttf"
def show_text(objekt, text,size=120, color =('#EDDF0E'), position=(750, 250), police = font_path ):
    'this function simplify the drawing of tex on screen'
    global menu_image

    font1 = pygame.font.Font(police, size)
    police_local = pygame.font.SysFont(police, size)
    text_surface = font1.render(text, True, color)
    text_rect = text_surface.get_rect()
    objekt.blit(text_surface, text_surface.get_rect(center = position))

def reset():
    global px1_start, py1_start,px2_start, py2_start, balls, balls2,coord, coord2
    balls = []
    balls2 = []
    p1.posx, p1.posy = px1_start, py1_start
    p2.posx, p2.posy = px2_start, py2_start
    p1.life  = 100
    p2.life = 100
    coord= set()
    coord2 = set()


band_im = pygame.transform.scale(pygame.image.load('band2.png'), (300, 200))
def band():
    screen.blit(band_im, (-10, 737))
    screen.blit(band_im, (250, 737))
    screen.blit(band_im, (400, 737))
    screen.blit(band_im, (600, 737))
    screen.blit(band_im, (800, 737))
    screen.blit(band_im, (1000, 737))
    screen.blit(band_im, (1200, 737))
    screen.blit(band_im, (1400, 737))


#intances of classes
px1_start, py1_start = 500, 300
px2_start, py2_start = 500, 500
p1 = Player1(p_top,px1_start, py1_start)#player 1
p2 = Player2(p_down,px2_start, py2_start)# player 2
b1 = Ball(1)
b2 = Ball(2)

#instances of bonus
# Initialisation
bonus = Bonus()
bonus2 = Bonus()
bonus3 = Bonus()
bonus4 = Bonus()

#------principal Loop-------
while runG:
    'principal loop'
    menu()
    # principal menue
    play_song(0)
    while runGame:

        draw_spielfeld(spielfeld_datei(champ))
        band()

        #bonus options
        bonus.update()
        bonus.draw(screen)
        bonus.check_collision(p1)
        bonus.check_collision(p2)
        bonus2.update()
        bonus2.draw(screen)
        bonus2.check_collision(p1)
        bonus2.check_collision(p2)
        bonus3.update()
        bonus3.draw(screen)
        bonus3.check_collision(p1)
        bonus3.check_collision(p2)
        bonus4.update()
        bonus4.draw(screen)
        bonus4.check_collision(p1)
        bonus4.check_collision(p2)

        p1.update()
        p2.update()

        #collision
        p1.wall_coll_rect()
        p2.wall_coll_rect()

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

        life()
        draw_lives()

        #print(p1touched, p2touched)


        #reset the colision ball-player
        p1touched = False
        p2touched = False
        winner_test()
        pygame.display.update()
        pygame.time.Clock().tick(60)
        if pygame.key.get_pressed()[pygame.K_ESCAPE]:
            runGame = False
            sys.exit()
        quitGame() #m #loop

    menu_end()





import pygame
import sys
import time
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


# player's blood background
#background_image = pygame.image.load("image 3.jpg")
#background_image = pygame.transform.scale(background_image, (1700, 170))


# Images for the players
p_top = pygame.image.load('f1/dw1.png')
p_down = pygame.image.load('f2/dw1.png')

#images bonus
bonus_im = pygame.image.load("bonus.png")
bonus_im = pygame.transform.scale(bonus_im,(50,50))

#variables von bonus
bonus_aktuel = None
bonus_next_times = random.randint(5000,10000)
bonus_last_times= pygame.time.get_ticks()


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
    sound_channel.play(sound_effect)              # Play the sound on the given channel

# Variables for player movements
up, up2 = False, False
down, down2 = False, False
left, left2 = False, False
right, right2 = False, False



class Player:
    # Constructor
    def __init__(self, image, posx, posy,life =6):
        self.image = image
        self.posx = posx
        self.posy = posy
        self.life = life
        self.immobilized = False
        self.immobilized_time = 0

    # Draw the player on the screen
    def draw(self, screen):
        screen.blit(self.image, (self.posx, self.posy))
        pygame.display.update()

    def update_immobilized(self):
        """METS A JOUR L'ETAT D'IMMOBILIZATION"""
        if self.immobilized and pygame.time.get_ticks() - self.immobilized_time > 10000:
            self.immobilized = False


# Player 1 class extending the Player class
class Player1(Player):

    def move(self):
        """Manages the movement of Player 1"""
        global up, down, left, right

        if not self.immobilized:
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
                self.posx = min(width - 32, self.posx + 10)  # Move right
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


        if not self.immobilized:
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
                self.posx = min(width - 32, self.posx + 10)  # Move right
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
                    p2touched = True  # if the ball touch the 1e player
                    balls.remove(ball)

                for (a, b) in coord:
                    mur_rect = p1.rect_coll(a, b)
                    if mur_rect.colliderect(balle_rect1) :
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
                    p1touched = True  # if the ball touch the 1e player
                    balls2.remove(ball2)

                for (a, b) in coord:
                    mur_rect = p1.rect_coll(a, b)
                    if mur_rect.colliderect(balle_rect2) : #if the ball hit the wall
                        balls2.remove(ball2)
                        break


    def draw_ball(self):
        """Draw the balls on the screen"""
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
            if keys[pygame.K_SPACE]:
                play_sound(songs[9])
                # mixer.music.load(songs[9])
                # mixer.music.play(1)
                pygame.time.delay(500)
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
            if keys[pygame.K_RCTRL]:
                play_sound(songs[9])
                pygame.time.delay(500)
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

# The remaining code handles loading the field, menu, and game

def life():
    global p1touched, p2touched


    if p1touched:
        p1.life -= 2
        play_sound(songs[10])
        pygame.time.delay(500)
        if p1.life == 0:
            play_sound(songs[11])
            show_text(objekt=screen, text='Game Over', size=100, position=(1000, 430), color='black')
            pygame.time.delay(1500)


    if p2touched:
        p2.life -= 2
        play_sound(songs[10])
        if p1.life == 0:
            play_sound(songs[11])
            pygame.time.delay(1000)
            # Ende= font.render(f'Game Over', True, 'dark')
            # screen.blit(Ende,(width//2, HEIGHT//2))

    #return print(p1.life,p2.life)

#BLOOD
def draw_lives():

    #screen.blit(background_image, (0, height-60))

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

#Classe Bonus
class Bonus:
    """bonus initialisieren"""
    def __init__(self, bonus_type, accessibles_positions):
        self.type = bonus_type
        self.x , self.y = random.choice(accessibles_positions)
        self.aktiv = True

    def draw(self, screen):
        if self.aktiv:
            screen.blit(bonus_im, (self.x, self.y))

    def check_collision(self, player):
        """verifie si le joueur collecte le bonus"""
        player_rect = pygame.Rect(player.posx, player.posy, 32, 32)
        bonus_rect = pygame.Rect(self.x, self.y, 50, 50)
        if self.aktiv and player_rect.colliderect(bonus_rect):
            self.apply_effekt(player)
            self.aktiv = False

    def aplly_effekt(self, player):
        """appliquer leffet du bonus au joueur"""
        if self.type == 'life':
            player.life = min(player.life + 2, 10)
            play_sound(songs[7])
        elif self.type == 'statut':
            player.immobilized = True
            player.immobilized_time = pygame.time.get_ticks()
            play_sound(songs[8])
        print(f"Bonus '{self.type}' collecté par le joueur!")

    def update(self, accessibles_positions):
        """reinitialise le bonus a une nouvelles position"""
        self.x, self.y = random.choice(accessibles_positions)
        self.aktiv = True










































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
    #play_song(0)
    global coord
    x, y = 0, 0
    accessibles_positions = set()
    print("accessibles-zones")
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
                accessibles_positions.add((x,y))
                x += stein.get_width()
        x = 0
        y += stein.get_height()
    return coord, accessibles_positions  # return the positions of Blocks



#--------Menu-----------------
runMenu = True
runMenuend = True
runGame = True
runG =True
champ =0

menu_image = pygame.image.load("menu/menue0.png")
menu_end = pygame.image.load("menu/menue0.png")
def menu():
    'this function manage the menu'
    global runMenu, runGame, champ, runG
    pygame.mixer.init()
    #loading of usefull musics

    pygame.mixer.music.load("sound/button/beep4.wav")

    play_song(1)
    while runMenu:
        #prinnting of text
        show_text(menu_image, 'GUERILLA',size= 145, police= poli[1],color=' blue',position=(872,100))# title


        pos = pygame.mouse.get_pos()# return the mouse position
        keys = pygame.key.get_pressed()
        screen.blit(menu_image, (0, 0))

        #Buttons for the Choice of the field
        bout1 = pygame.draw.rect(screen, ('dark green'), (50, 500, 150, 50))

        bout2 = pygame.draw.rect(screen, ('dark violet'), (50, 600, 150, 50))
        bout3 = pygame.draw.rect(screen, ('#DED10D'), (50, 700, 150, 50))
        bout_exit = pygame.draw.rect(screen, ('dark red'), (1400, 700, 150, 50))

        #Texte on Button
        show_text(objekt =screen, text ='Spielfeld 1',size = 20, position=(120, 530), color='white') #text1
        show_text(objekt =screen, text='Spielfeld 2',size = 20, position=(120, 630), color='white')# text2
        show_text(objekt =screen, text='Spielfeld 3',size = 20, position=(120, 730), color='white')#text3
        show_text(objekt =screen, text='Exit',size = 20, position=(1470, 730), color='white')#text4

        if bout1.collidepoint(pos):

            pygame.draw.rect(screen, ('green'), (50, 500, 150, 50))
            show_text(objekt=screen, text='Spielfeld 1', size=20, position=(120, 530), color='white')  # text1

            if pygame.mouse.get_pressed()[0] == 1:
                play_song(7)
                pygame.time.delay(500)
                champ = 0
                runMenu = False
                runG, runGame = True, True
        if bout2.collidepoint(pos):
            pygame.draw.rect(screen, ('violet'), (50, 600, 150, 50))
            show_text(objekt =screen, text='Spielfeld 2',size = 20, position=(120, 630), color='white')# text2

            if pygame.mouse.get_pressed()[0] == 1:
                play_song(7)
                pygame.time.delay(500)
                champ = 1
                runMenu = False
                runG, runGame = True, True
        if bout3.collidepoint(pos):
            pygame.draw.rect(screen, ('#FFF00F'), (50, 700, 150, 50))
            show_text(objekt =screen, text='Spielfeld 3',size = 20, position=(120, 730), color='white')#text3

            if pygame.mouse.get_pressed()[0] == 1:
                play_song(7)
                pygame.time.delay(500)
                champ = 2
                runMenu = False
                runG, runGame = True, True
        if bout_exit.collidepoint(pos):
            pygame.draw.rect(screen, ('red'), (1400, 700, 150, 50))
            show_text(objekt =screen, text='Exit',size = 20, position=(1470, 730), color='white')#text4

            if pygame.mouse.get_pressed()[0] == 1:
                play_song(5)
                pygame.time.delay(700)
                pygame.mixer.music.set_volume(10)
                sys.exit()
        pygame.display.update()
        quitGame()

def menu_end():
    'this function manage the menu'
    global runMenu, runGame, champ, runG
    pygame.mixer.init()

    #loading of usefull musics
    pygame.mixer.music.load("sound/button/beep4.wav")

    play_song(2)
    while runMenuend:
        'manage the menu after the game ends'
        #prinnting of text
        show_text(menu_image, 'WINNER', position=(880,500), color='green', police = poli[1])# Winner
        show_text(menu_image, winner_test(), position=(880, 670), police= poli[0])  # Winner
        #show_text(screen, 'Noch mal Spielen?',position=(750, 500), color='green')   # question

        pos = pygame.mouse.get_pos()# return the mouse position
        keys = pygame.key.get_pressed()
        screen.blit(menu_image, (0, 0))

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
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            # Game is over
            sys.exit()

def winner_test():
    'look for the winner'
    global runGame
    runGame = True
    winner =''
    if p1.life <=0:
        winner = 'Player2'
        runGame = False
    if p2.life <=0:
        winner = 'Player1'
        runGame = False
    return winner
#title of the game
font_path = "police/Hakime Script.ttf"
font_path2 = "police/Happy Summer.ttf"
poli = [font_path, font_path2, 'Arial', 'Warning']

def show_text(objekt, text,size=120, color =('#EDDF0E'), position=(750, 250), police = poli[0]):
    'this function simplify the drawing of tex on screen'
    global menu_image

    font1 = pygame.font.Font(police, size)
    police_local = pygame.font.SysFont(police, size)
    text_surface = font1.render(text, True, color)
    text_rect = text_surface.get_rect()
    objekt.blit(text_surface, text_surface.get_rect(center = position))


def generate_bonus(accessibles_positions):
    """generate a bonus when a bonus is not activate"""

    if accessibles_positions:
        print("accessiblles-zones are: ", accessibles_positions)
        bonus_type = random.choice(list(bonus_types.keys()))
        print(f"Bonus type selected: {bonus_type}")
        bonus = Bonus(bonus_type, list(accessibles_positions))
        print(f"Bonus generated at position: ({bonus.x}, {bonus.y})")
        print(f"Bonus généré : {bonus_type} à la position ({bonus.x}, {bonus.y})")
        return bonus
    else:
        print("No accessible zones available.")
    return None


#intances of classes
p1 = Player1(p_top,80,300)#player 1
p2 = Player2(p_down,500,500)# player 2
b1 = Ball(1)
b2 = Ball(2)

bgs = pygame.image.load("bg/bgs"+str(champ)+".png")# created image of the playground ---alternativ solution


bonus_types = { 'life': None, 'statut': None }

current_time = pygame.time.get_ticks()

while runG:
    'principal loop'
    menu()  # principal menue
    play_song(0)
    while runGame:
        current_time = pygame.time.get_ticks()
        screen.fill((0, 0, 0))

        'loop of the game'
        feld = spielfeld_datei(champ) # play ground
        coord, accessibles_positions = draw_spielfeld(feld)
        print("Accessible zones before generating bonus:", accessibles_positions)

        if not bonus_aktuel and (current_time - bonus_last_times > bonus_next_times):
            bonus_aktuel = generate_bonus(accessibles_positions)
            bonus_last_times = current_time
            bonus_next_times = random.randint(5000,10000)

        #mise a jour et dessin du bonus
        for bonus in bonus_types.values():
            if bonus:
                bonus.check_collision(p1)
                bonus.check_collision(p2)
                bonus.draw(screen)

       #afficher le bonus si actif
        if bonus_aktuel and bonus_aktuel.aktiv:
            bonus_aktuel.draw(screen)
            print("bonnus generer")
        else:
            print("nichts")

        #misse a jour de letatt de limmobilisation
        p1.update_immobilized()
        p2.update_immobilized()

        if not p1.immobilized:
            p1.wall_coll_rect()
            p1.move()
        p1.draw(screen)

        if not p2.immobilized:
            p2.wall_coll_rect()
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


        if current_time - bonus_last_times > bonus_next_times:
            bonus_aktuel = generate_bonus(feld)
            bonus_last_times = current_time
            bonus_next_times = random.randint(5000,10000)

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

pygame.quit()

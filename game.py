#import all the files
import pygame
import random
import sys
from player import Player
from damage1 import Damagedplayer
from missile import Missile
from meteor import Meteor
from enemy_ship import Enemy
from enemy_missile import Enemymissile
from scoreboard import Scoreboard
from level import Level
from levels_title import Title
from powerup import Powerup

#set the game dimensions
TS = 50
WIDTH = 15*TS
HEIGHT = 14*TS
SIZE = (WIDTH,HEIGHT)

#initiate pygame
pygame.init()

#create the screen
screen = pygame.display.set_mode(SIZE)

#make some sounds for when you shoot
pygame.mixer.init()
background_music = pygame.mixer.Sound(r"music.wav")
background_music.set_volume(0.55)
missile_sound = pygame.mixer.Sound(r"kenney_space-shooter-remastered\Bonus\sfx_laser1.ogg")
missile_sound.set_volume(0.65)
die = pygame.mixer.Sound(r"kenney_space-shooter-remastered\Bonus\sfx_lose.ogg")
die.set_volume(1.0)

#create a scoreboard
scoreboard = Scoreboard("SCORE: 0", 13*TS, 20)

#create levels with different limits for meteors and enemy ships
levels = [
    Level("LEVEL 1", 5, 20, 5, 20, 1, 0, 0, 200),
    Level("LEVEL 2", 6, 24, 5, 20, 1, 0, 0, 440),
    Level("LEVEL 3", 7, 28, 5, 20, 2, 0, 0, 720),
    Level("LEVEL 4", 8, 32, 5, 20, 2, 2, 1, 1040),
    Level("LEVEL 5", 9, 36, 5, 20, 3, 3, 1, 1400),
    Level("LEVEL 6", 10, 50, 6, 30, 3, 4, 1, 1900),
    Level("LEVEL 7", 10, 60, 7, 42, 4, 5, 1, 2500),
    Level("LEVEL 8", 10, 70, 8, 56, 4, 6, 1, 3200),
    Level("LEVEL 9", 10, 80, 9, 72, 5, 7, 1, 4000),
    Level("LEVEL 10", 10, 90, 10, 90, 5, 8, 1, 4900),
    ]



#create the initial level and the way to call it
level = 0
new_level = levels[level]

#make the titles for each screen
introtitle = Title("Press space to begin", 375, 11*TS, font_size=40)

instruction1 = Title("Press space to shoot at the enemies!",375, 3*TS, font_fn=(r"Space_Grotesk\SpaceGrotesk-VariableFont_wght.ttf"), font_size=40)
instruction2 = Title("Dodge the missiles and meteors",375, 5*TS, font_fn=(r"Space_Grotesk\SpaceGrotesk-VariableFont_wght.ttf"), font_size=40)
instruction3 = Title("by using WASD and ARROW keys", 375, 6*TS, font_fn=(r"Space_Grotesk\SpaceGrotesk-VariableFont_wght.ttf"), font_size=40)
instruction4 = Title("Be careful!",375, 8*TS, font_fn=(r"Space_Grotesk\SpaceGrotesk-VariableFont_wght.ttf"), font_size=40)
instruction5 = Title("Once your health bar reaches zero",375,9*TS, font_fn=(r"Space_Grotesk\SpaceGrotesk-VariableFont_wght.ttf"), font_size=40)
instruction6 = Title("you'll die...",375,10*TS, font_fn=(r"Space_Grotesk\SpaceGrotesk-VariableFont_wght.ttf"), font_size=40)

title = Title("NEW LEVEL", 375, 6*TS)
endtitle = Title("You died. . . \nEnter your name below to save your score:", 375, TS, font_size=25)
health_title = Title("Health:", 48,20,font_size=20)

#load the image of the ship
image = pygame.image.load(r"kenney_space-shooter-remastered\Backgrounds\purple.png")
bg = pygame.transform.scale(image, (2*TS,2*TS))

#make the player
player = Player(375,10*TS)

#call pygame clock
clock = pygame.time.Clock()

#make the lists for the ships, meteors, and missiles
missiles = []
meteors = []
enemy_ships = []
enemy_missiles = []
powerups = []

#initialize the meteors and enemy ships
meteors_in_round = 0
enemy_ships_in_round = 0
powerups_in_round = 0
         
#play the background music
background_music.play(-1)

#create the health bar
box_width = 150
            
#instruction loop
running = 1
while running:
    #create the background
    for x in range(0,15*TS,TS):
        for y in range(0,14*TS,TS):
            screen.blit(bg,(x,y))
    instruction1.draw(screen)
    instruction2.draw(screen)
    instruction3.draw(screen)
    instruction4.draw(screen)
    instruction5.draw(screen)
    introtitle.draw(screen)
    #flip the display
    pygame.display.flip()
    #get events and make sure that the game can be closed
    events = pygame.event.get()
    for e in events:
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_SPACE:
                running = 0
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

#make the main game loop
running = 1
while running:
    #create the background
    for x in range(0,15*TS,TS):
        for y in range(0,14*TS,TS):
            screen.blit(bg,(x,y))
    
    #draw the health bar
    health_title.draw(screen)
    health_bar = pygame.Rect(100,10,box_width,25)
    if box_width == 0:
        running = 0
        die.play()
    elif box_width < 75:
        color = (255,0,0)
    else:
        color = (0,255,0)
    pygame.draw.rect(screen, color, health_bar)
    #draw the player
    player.draw(screen)
    #update the player so it can shoot 
    player.update()
    #call pygame events
    events = pygame.event.get()
    #call the operation to move the ship
    player.move_ship()
    #create the missile and meteor lists and delete whatever flies off the screen
    meteors = [m for m in meteors if m.y < 14*TS+50]
    missiles = [m for m in missiles if m.y > -50]
    enemy_missiles = [e for e in enemy_missiles if e.y < 14*TS+50]
    #call the events
    for e in events:
        if e.type == pygame.QUIT:
            running = 0
        if e.type == pygame.KEYDOWN:
            #if you press space, the player shoots
            if e.key == pygame.K_SPACE:
                missiles.append(Missile(*player.get_tip()))
                missile_sound.play()
    #update the missiles and draw them on the screen            
    for m in missiles:
        m.update()
        m.draw(screen)
    #do the same for the powerups
    for p in powerups:
        p.update(1)
        p.draw(screen)
    #draw the meteors
    for m in meteors:
        m.update(new_level.meteor_speed)
        m.draw(screen)
    #draw the enemy ships
    for e in enemy_ships:
        e.update()
        e.draw(screen)
    #draw the enemy missiles
    for e in enemy_missiles:
        e.update()
        e.draw(screen)
    #create a limit on the meteors, enemy ships, and powerups
    if random.randint(0,100) == 1 and len(meteors) < new_level.max_meteors and meteors_in_round < new_level.meteor_total:
        meteors.append(Meteor(random.randint(20,15*TS-43),0))
        meteors_in_round += 1
    if random.randint(0,100) == 1 and len(enemy_ships) < new_level.max_enemy_ships and enemy_ships_in_round < new_level.enemy_ship_total:
        enemy_ships.append(Enemy(random.randint(20,15*TS-84),0))
        enemy_ships_in_round += 1
    if random.randint(0,100) == 1 and len(powerups) < new_level.max_powerups and powerups_in_round < new_level.powerups:
        powerups.append(Powerup(random.randint(20,15*TS-43),0))
        powerups_in_round += 1
    #make the enemy ships shoot randomly
    for e in enemy_ships:
        if random.randint(0,60) == 1:
            enemy_missiles.append(Enemymissile(*e.get_tip()))
            break
    #create a for loop using a copy, not the original, of the missiles dictionary for when the missiles hit enemy ships
    for m in missiles[:]:
        for enemy in enemy_ships[:]:
            #if a missile hits an enemy ship, remove the missile and enemy ship, make each ship worth 20 points
            if m.rect.colliderect(enemy.rect):
                enemy_ships.remove(enemy)
                missiles.remove(m)
                scoreboard.points(20)
                break
    #do the same for powerups
    for p in powerups[:]:
        for enemy in enemy_ships[:]:
            if p.rect.colliderect(enemy.rect):
                powerups.remove(p)
                enemy_ships.remove(enemy)
                break
        if p.rect.colliderect(player.rect):
            box_width = 150
            player = Player(player.x, player.y)
            powerups.remove(p)
            
    #do the same for the enemy missiles and meteors
    for missile in enemy_missiles[:]:
        #if an enemy missile hits the player, make the health bar diminish
        if missile.rect.colliderect(player.rect):
            enemy_missiles.remove(missile)
            box_width -= 10
            if box_width < 75:
                player = Damagedplayer(player.x, player.y)

    for m in meteors[:]:
        #if a meteor hits the player, end the loop
        if m.rect.colliderect(player.rect):
            running = 0
            die.play()
            
    #draw the scoreboard and flip the display
    scoreboard.draw(screen)
    pygame.display.flip()
    #slow the game to 60 fps
    clock.tick(60)
    pygame.display.set_caption("Space game")
    
    #make a loop for each level
    if new_level.goal < 4900 and scoreboard.read_scoreboard() >= new_level.goal:
        #make each level increase by one
        level += 1
        #call the level
        new_level = levels[level]
        #clear the ships, missiles, and meteors at the end of each level and reset them all
        enemy_ships.clear()
        enemy_missiles.clear()
        meteors.clear()
        missiles.clear()
        powerups.clear()
        powerups_in_round = 0
        meteors_in_round = 0
        enemy_ships_in_round =0
        #create the screen again to draw over the previous game screen
        for x in range(0,15*TS,TS):
            for y in range(0,14*TS,TS):
                screen.blit(bg,(x,y))
        #make the new level and flip the display
        title.draw(screen)
        pygame.display.flip()
        #make the screen pause for a couple seconds
        title.delay()


#create the font for the final score page at the end of the game
font_fn = r"Honk\Honk-Regular-VariableFont_MORF,SHLN.ttf"
font = pygame.font.Font(font_fn, 32)
input_box = pygame.Rect(5*TS, 3*TS, 8*TS, TS)
user_text = ''
filename = "scores.txt"


#create a loop at the end to save scores
running = 1
while running:
    filename = "scores.txt"
    events = pygame.event.get()
    for e in events:
        if e.type == pygame.QUIT:
            running = 0
        #make it so that you can type your name in the box
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_BACKSPACE:
                user_text = user_text[:-1]
            #pressing enter writes your name and score to the file and ends the game
            elif e.key == pygame.K_RETURN:
                with open(filename, 'a') as file_object:
                    file_object.write(f"{user_text}: {scoreboard.read_scoreboard()}\n")
                user_text = ''
                running = 0
            #any key pressed other than backspace, enter, or return prints that key
            else:
                user_text += e.unicode
        else:
            active = False

    #make the background screen
    for x in range(0,15*TS,TS):
        for y in range(0,14*TS,TS):
            screen.blit(bg,(x,y))
    endtitle.draw(screen)
    
    #read the scores file and print out the saved scores on the screen
    with open("scores.txt", "r") as file_object:
        lines = file_object.read().splitlines()
        # Sort from least to greatest by the number after ": "
        lines.sort(key=lambda line: int(line.split(": ")[1]), reverse=True)
        for i, content in enumerate(lines):
            score_surface = font.render(content, True, (255, 255, 255))
            screen.blit(score_surface, (300, 300 + i * 30))
            
    
    #complete the text rendering
    txt_surface = font.render(user_text, True, (255,255,255))
    #make the width of the box and if the text is longer than the current box, widen it
    width = max(200,txt_surface.get_width()+10)
    input_box.w = width
    #blit the box onto the screen
    screen.blit(txt_surface, (input_box.x+5, input_box.y+5))
    pygame.draw.rect(screen, (255,255,255), input_box, 2)
    pygame.display.flip()


pygame.quit()
import pygame
from sys import exit
from random import randint, choice

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        player_walk_1 = pygame.image.load('pygame sprites/slime (1).png').convert_alpha()
        player_walk_2 = pygame.image.load('pygame sprites/slime (2).png').convert_alpha()
        self.player_walk = [player_walk_1, player_walk_2]
        self.player_index = 0
        self.player_jump = pygame.image.load('pygame sprites/slime (3).png').convert_alpha()
        
        self.image = self.player_walk[self.player_index]
        self.rect = self.image.get_rect(midbottom = (80, 300))
        self.gravity = 0

        self.jump_sound = pygame.mixer.Sound('pygame sprites/smw_jump.wav')
        self.jump_sound.set_volume(2)

    def player_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE] and self.rect.bottom >= 300:
            self.gravity = -20
            self.jump_sound.play()
    
    def apply_gravity(self):
        self.gravity += 1
        self.rect.y += self.gravity
        if self.rect.bottom >= 300:
            self.rect.bottom = 300

    def animation_state(self):
        if self.rect.bottom < 300:
            self.image = self.player_jump
        else:
            self.player_index += 0.1
            if self.player_index >= len(self.player_walk): self.player_index = 0
            self.image = self.player_walk[int(self.player_index)]
    
    def update(self):
        self.player_input()
        self.apply_gravity()
        self.animation_state()

class Obstacle(pygame.sprite.Sprite):
    def __init__(self, type):
        super().__init__()
        
        if type == "flappy bird":
            flappy_bird_1 = pygame.image.load('pygame sprites/flappy bird.png').convert_alpha()
            flappy_bird_2 = pygame.image.load('pygame sprites/flappy bird (1).png').convert_alpha()
            self.frames = [flappy_bird_1, flappy_bird_2]
            if choice([1, 2]) == 1: y_pos = 210
            else: y_pos = 250
        
        else:
            snail_1 = pygame.image.load('pygame sprites/snail.png').convert_alpha()
            snail_2 = pygame.image.load('pygame sprites/snail (1).png').convert_alpha()
            self.frames = [snail_1, snail_2]
            y_pos = 300
        
        self.animation_index = 0
        self.image = self.frames[self.animation_index]
        self.rect = self.image.get_rect(midbottom = (randint(900, 1100), y_pos))

    def animation_state(self):
        self.animation_index += 0.1
        if self.animation_index >= len(self.frames): self.animation_index = 0
        self.image = self.frames[int(self.animation_index)]

    def update(self):
        self.animation_state()
        self.rect.x -= 6
        self.destroy()

    def destroy(self):
        if self.rect.x <= -100:
            self.kill()

class Decorations(pygame.sprite.Sprite):
    def __init__(self, type):
        super().__init__()
        match type:
            case "tree 1":
                self.image = pygame.image.load("pygame sprites/tree 1.png").convert_alpha()
            case "tree 2":
                self.image = pygame.image.load("pygame sprites/tree 2.png").convert_alpha()
            case "tree 3":
                self.image = pygame.image.load("pygame sprites/tree 3.png").convert_alpha()
            case "tree 4":
                self.image = pygame.image.load("pygame sprites/tree 4.png").convert_alpha()
            case "tree 5":
                self.image = pygame.image.load("pygame sprites/tree 5.png").convert_alpha()
            case "bush 1":
                self.image = pygame.image.load("pygame sprites/bush 1.png").convert_alpha()
            case "bush 2":
                self.image = pygame.image.load("pygame sprites/bush 2.png").convert_alpha()
            
        self.rect = self.image.get_rect(midbottom = (randint(900, 1100), 300))
    
    def update(self):
        self.rect.x -= 5
        self.destroy()

    def destroy(self):
        if self.rect.x <= -100:
            self.kill()

def display_score():
    current_time = int(pygame.time.get_ticks()/1000) - start_time
    score_surf = font.render(f"Score: {current_time}", False, "Black")
    score_rect = score_surf.get_rect(center = (400,50))
    screen.blit(score_surf, score_rect)
    return current_time

def collision_sprite():
    if pygame.sprite.spritecollide(player.sprite, obstacle_group, False):
        obstacle_group.empty()
        return False
    else:
        return True

def move_ground():
    global ground_rect, ground_rect_2
    ground_rect.x -= 5
    ground_rect_2.x -= 5
    if ground_rect.x <= -800:
        ground_rect.x = 800
    if ground_rect_2.x <= -800:
        ground_rect_2.x = 800


pygame.init()
screen = pygame.display.set_mode((800, 400))
pygame.display.set_caption("Slime Runner")
pygame_icon = pygame.image.load('pygame sprites/slime (1).png')
pygame.display.set_icon(pygame_icon)

clock = pygame.time.Clock()
font = pygame.font.Font('pygame sprites/Minecraft.ttf', 30)
game_active = False
start_time = 0
score = 0
best = 0

#BG Music
bg_music = pygame.mixer.Sound('pygame sprites/bg music.wav')
bg_music.play(loops = -1)

#Groups
player = pygame.sprite.GroupSingle()
player.add(Player())
obstacle_group = pygame.sprite.Group()
decoration_group = pygame.sprite.Group()

#Level
ground_surf = pygame.image.load('pygame sprites/ground.png').convert()
ground_rect = ground_surf.get_rect(topleft = (0,300))
ground_rect_2 = ground_surf.get_rect(topleft = (800,300))

sky_surf = pygame.image.load('pygame sprites/background.png').convert()

#Ttile Screen
title_surf = font.render("Slime Runner", False, "White")
title_rect = title_surf.get_rect(center = (400, 50))
title_screen = pygame.image.load('pygame sprites/title screen (1).png').convert()
title_screen_rect = title_screen.get_rect(topleft = (0,0))

game_over = font.render("Game Over!", False, "White")
game_over_rect = game_over.get_rect(center = (400, 50)) 

player_stand = pygame.image.load('pygame sprites/slime_stand.png').convert_alpha()
player_stand_rect = player_stand.get_rect(center = (400,150))
messsage_surf = font.render("Press Space to Jump! Avoid the Enemies!", False, "White")
messsage_rect = messsage_surf.get_rect(center = (400, 350))

#Timer
obstacle_timer = pygame.USEREVENT + 1
pygame.time.set_timer(obstacle_timer, 1000)

decoration_timer = pygame.USEREVENT + 2
pygame.time.set_timer(decoration_timer, 1000)


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        if game_active:
            if event.type == obstacle_timer:
                obstacle_group.add(Obstacle(choice(['flappy bird','snail','snail'])))
            
            if event.type == decoration_timer:
                decoration_group.add(Decorations(choice(["tree 1", "tree 2", "tree 3", "tree 4", "tree 5", "bush 1", "bush 2"])))
    
        else:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                game_active = True
                start_time = int(pygame.time.get_ticks() / 1000)
                
    if game_active:
        #Background
        screen.blit(sky_surf,(0,0))
        screen.blit(ground_surf, ground_rect)
        screen.blit(ground_surf, ground_rect_2)
        move_ground()
        score = display_score()

        #Decorations
        decoration_group.draw(screen)
        decoration_group.update()

        #Player
        player.draw(screen)
        player.update()

        #Enemy
        obstacle_group.draw(screen)
        obstacle_group.update()

        #Collision
        game_active = collision_sprite()

    else:
        decoration_group.empty()
        spawn_rate = 1000

        screen.blit(title_screen, title_screen_rect)
        screen.blit(player_stand, player_stand_rect)
        
        score_message = font.render(f"Your score: {score}", False, "White")
        score_message_rect = score_message.get_rect(center = (400, 330))

        best_message = font.render(f"Best: {best}", False, "White")
        best_message_rect = best_message.get_rect(center = (400, 360))


        if score == 0:
            screen.blit(messsage_surf, messsage_rect)
            screen.blit(title_surf, title_rect)
        else:
            screen.blit(game_over, game_over_rect)
            screen.blit(score_message, score_message_rect)
            screen.blit(best_message, best_message_rect)
            if score > best:
                best = score
            
        
    pygame.display.update()
    clock.tick(60)
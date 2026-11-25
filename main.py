import pygame
from tkinter import messagebox
import math

pygame.init()
pygame.display.set_caption("Sqaure's Challenge")
pygame.display.set_icon(pygame.image.load('player.png'))

screen = pygame.display.set_mode((750, 750))
clock = pygame.time.Clock()
width, height = screen.get_size()
arrow_state = 'ready'
entites = []
degrees = 0
boost = 0
size = 100
dt = 0

class Main:
    def __init__(self, window):
        self.window = window

class Entity:
    def __init__(self, image, position):
        self.image = image
        self.x_position = position[0]
        self.y_position = position[1]

    def draw(self):
        screen.blit(pygame.image.load(self.image), (self.x_position, self.y_position))

player = Entity('player.png', [(width / 2) - 50, 0])
entites.append(player)
entites.append(Entity('opponent.png', [(width / 2) - 200, (height / 2) - 200]))
entites.append(Entity('opponent.png', [(width / 2), (height / 2) - 40]))
entites.append(Entity('opponent.png', [(width / 2) + 200, (height / 2) + 200]))

# player_image = 
# player = [(width / 2) - 50, 0]

# def player():
#     screen.blit(player_image, (player[0], player[1]))

# opponent_image = pygame.image.load('opponent.png')
# opponent_coordinates = [(width / 2) - 50, (height / 2) - 50]

# def opponent():
#     screen.blit(opponent_image, (entity.x_position, entity.y_position))

goal = pygame.image.load('goal.png')
goal_coordinates = [(width / 2) - 50, (height / 2) + 250]

# arrow_coordinates = [0, 0]

# def arrow():
#     screen.blit(pygame.image.load('arrow.png'), (player[0] + 50, arrow_coordinates[1]))

#     arrow_coordinates[1] += 10
    
#     if arrow_coordinates[1] >= height:
#         arrow_state = 'ready'

while True:
    screen.fill("white")

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit

    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        if player.y_position > 0:
            player.y_position -= (300 + boost) * dt + boost
    if keys[pygame.K_s]:
        if player.y_position + size < height:
            player.y_position += (300 + boost) * dt + boost
    if keys[pygame.K_a]:
        if player.x_position > 0:
            player.x_position -= (300 + boost) * dt + boost
    if keys[pygame.K_d]:
        if player.x_position + size < width: 
            player.x_position += (300 + boost) * dt + boost
    if keys[pygame.K_SPACE]:
        boost = 20
    else:
        boost = 0

    degrees += 1
    if degrees >= 365:
        degrees = 0
                
    for entity in entites:
        entity.draw()

        if entity.image == "opponent.png":
            if abs(player.x_position - entity.x_position) < size and abs(player.y_position - entity.y_position) < size:
                messagebox.showinfo("Game Over!", "You have got hit!")
                player.x_position = (width / 2) - 50
                player.y_position = 0
        
            entity.x_position += math.cos(math.radians(degrees)) * 5
            entity.y_position += math.sin(math.radians(degrees)) * 5

    screen.blit(goal, (goal_coordinates[0], goal_coordinates[1]))

    if abs(player.x_position - goal_coordinates[0]) < size and abs(player.y_position - goal_coordinates[1]) < size:
            messagebox.showinfo("Victory!", "You have made it to the finish line!")
            player.x_position = (width / 2) - 50
            player.y_position = 0

    pygame.display.flip()
    dt = clock.tick(60) / 1000
import pygame
from tkinter import messagebox
import math

images = {
    "player": "player.png",
    "big_obstacle": "big_obstacle.png",
    "goal": "goal.png",
    "heart": "heart.png"
}

pygame.init()
pygame.display.set_caption("Square's Challenge")
pygame.display.set_icon(pygame.image.load('player.png'))

screen = pygame.display.set_mode((750, 750))
clock = pygame.time.Clock()
width, height = screen.get_size()
arrow_state = 'ready'
hearts = 3
sprite_list = []
degrees = 0
boost = 0
size = 100
dt = 0

class Sprites:
    def __init__(self, image, x_position, y_position):
        self.image = image
        self.x_position = x_position
        self.y_position = y_position

    def draw(self):
        screen.blit(pygame.image.load(self.image), (self.x_position, self.y_position))

player = Sprites(images["player"], **{"x_position": (width / 2) - 50, "y_position": 0})
goal = Sprites(images["goal"], **{"x_position": (width / 2) - 50, "y_position": (height / 2) + 250})

sprite_list.append(player)
sprite_list.append(goal)
sprite_list.append(Sprites(images["big_obstacle"], **{"x_position": (width / 2) - 200, "y_position": (height / 2) - 200}))
sprite_list.append(Sprites(images["big_obstacle"],  **{"x_position": (width / 2), "y_position": (height / 2) - 40})) 
sprite_list.append(Sprites(images["big_obstacle"],  **{"x_position": (width / 2) + 200, "y_position": (height / 2) + 200})) 

while True:
    screen.fill("white")

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit

    if hearts != 0:
        for i in range(hearts):
            screen.blit(pygame.image.load('heart.png'), (i * 25, 0))
    else:
        messagebox.showinfo("Game Over!", "Out of Tries!")
        break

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
                
    for sprite in sprite_list:
        sprite.draw()

        if sprite.image == "big_obstacle.png" or sprite.image == "goal.png":
            if abs(player.x_position - sprite.x_position) < size and abs(player.y_position - sprite.y_position) < size:
                if sprite.image == "big_obstacle.png":
                    hearts -= 1
                    player.x_position = (width / 2) - 50
                    player.y_position = 0
                else:
                    messagebox.showinfo("Victory!", "You have made it to the goal point Congrats!")
                    player.x_position = (width / 2) - 50
                    player.y_position = 0

            if sprite.image == "big_obstacle.png":
                sprite.x_position += math.cos(math.radians(degrees)) * 5
                sprite.y_position += math.sin(math.radians(degrees)) * 5

    pygame.display.flip()
    dt = clock.tick(60) / 1000
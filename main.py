import pygame
from tkinter import messagebox
import math

screen = pygame.display.set_mode((750, 750))
clock = pygame.time.Clock()
width, height = screen.get_size()
hearts = 3
object_list = []
degrees = 0
boost = 0
size = 100
dt = 0

OBJECTS_IMAGE = {
    "player": pygame.image.load("player.png"),
    "big_obstacle": pygame.image.load("obstacle.png"),
    "goal": pygame.image.load("goal.png"),
    "heart": pygame.image.load("heart.png"),
}

pygame.init()
pygame.display.set_caption("Square's Challenge")
pygame.display.set_icon(OBJECTS_IMAGE["player"])

class Object:
    def __init__(self, name, image, x_position, y_position):
        self.name = name
        self.image = image
        self.x_position = x_position
        self.y_position = y_position

    def draw(self):
        screen.blit(self.image, (self.x_position, self.y_position))

player = Object("player", OBJECTS_IMAGE["player"], **{"x_position": (width / 2) - 50, "y_position": 0})
goal = Object("goal", OBJECTS_IMAGE["goal"], **{"x_position": (width / 2) - 50, "y_position": (height / 2) + 250})

object_list.append(player)
object_list.append(goal)
object_list.append(Object("obstacle", OBJECTS_IMAGE["big_obstacle"], **{"x_position": (width / 2) - 200, "y_position": (height / 2) - 200}))
object_list.append(Object("obstacle", OBJECTS_IMAGE["big_obstacle"],  **{"x_position": (width / 2), "y_position": (height / 2) - 40})) 
object_list.append(Object("obstacle", OBJECTS_IMAGE["big_obstacle"],  **{"x_position": (width / 2) + 200, "y_position": (height / 2) + 200})) 

def collision(sprite):
    global hearts

    if sprite.name == "obstacle" or sprite.name == "goal":
                if abs(player.x_position - sprite.x_position) < size and abs(player.y_position - sprite.y_position) < size:
                    if sprite.name == "obstacle":
                        hearts -= 1
                        player.x_position = (width / 2) - 50
                        player.y_position = 0

                        return False
                    else:
                        messagebox.showinfo("Victory!", "You have made it to the goal point Congrats!")
                        player.x_position = (width / 2) - 50
                        player.y_position = 0

                        return True

    if hearts > 0:
        for i in range(hearts):
                screen.blit(pygame.image.load('heart.png'), (i * 25, 0))
        return False
    else:
        return True

def setup():
    screen.fill("white")

    for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit

def motion(sprite):
    global degrees 

    degrees += 1

    if degrees >= 365:
        degrees = 0

    sprite.x_position += math.cos(math.radians(degrees)) * 5
    sprite.y_position += math.sin(math.radians(degrees)) * 5

def controls():
    global boost
    
    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE]:
            boost = 20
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

    boost = 0
            
while True:
    setup()
    controls()
                
    for sprite in object_list:
        sprite.draw()

        collision(sprite)

        if hearts == 0:
            messagebox.showinfo("Game Over!", "Out of Tries!")
        
            raise SystemExit
          

        if sprite.name == "obstacle":
            motion(sprite)

    pygame.display.flip()
    dt = clock.tick(60) / 1000
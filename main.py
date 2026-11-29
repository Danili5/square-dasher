import pygame
from tkinter import messagebox
import math

# refactor from here
screen = pygame.display.set_mode((750, 750))
clock = pygame.time.Clock()
WIDTH, HEIGHT = screen.get_size()

size = 100
hearts = 3
degrees = 0
boost = 0

dt = 0
# refactor to here

class Object:
    def __init__(self, name, x_position, y_position):
        self.name = name
        self.x_position = x_position
        self.y_position = y_position
        self.image = pygame.image.load(name + ".png")

    def draw(self):
        screen.blit(self.image, (self.x_position, self.y_position))

objects = {
    "player": Object("player", WIDTH / 2 - 50, 0),
    "goal": Object("goal", WIDTH / 2 - 50, HEIGHT / 2 + 250),
}

for i in range(3):
    objects["heart_" + str(i + 1)] = Object("heart", i * 25, 0)
    objects["obstacle_" + str(i + 1)] = Object("obstacle", WIDTH / 2 + i * 200, HEIGHT / 4 + i * 200)

def collision(object):
    global hearts

    if object.name == "obstacle" or object.name == "goal":
                if abs(objects["player"].x_position - object.x_position) < size and abs(objects["player"].y_position - object.y_position) < size:
                    if object.name == "obstacle":
                        hearts -= 1
                        objects["heart_" + str(hearts + 1)].x_position = -100

                        objects["player"].x_position = (WIDTH / 2) - 50
                        objects["player"].y_position = 0
                
                        if hearts == 0:
                            objects["heart_0"].x_position = -100
                            messagebox.showinfo("Game Over!", "Out of Tries!")
                            raise SystemExit
                    else:
                        messagebox.showinfo("Victory!", "You have made it to the goal point Congrats!")
                        objects["player"].x_position = (WIDTH / 2) - 50
                        objects["player"].y_position = 0

                        return True

def setup():
    screen.fill("white")

    for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit

def motion(object):
    global degrees 

    degrees += 1

    if degrees >= 365:
        degrees = 0

    object.x_position += math.cos(math.radians(degrees)) * 5
    object.y_position += math.sin(math.radians(degrees)) * 5

def controls():
    global boost
    
    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE]:
            boost = 20
    if keys[pygame.K_w]:
        if objects["player"].y_position > 0:
            objects["player"].y_position -= (300 + boost) * dt + boost
    if keys[pygame.K_s]:
        if objects["player"].y_position + size < HEIGHT:
            objects["player"].y_position += (300 + boost) * dt + boost
    if keys[pygame.K_a]:
        if objects["player"].x_position > 0:
            objects["player"].x_position -= (300 + boost) * dt + boost
    if keys[pygame.K_d]:
        if objects["player"].x_position + size < WIDTH: 
            objects["player"].x_position += (300 + boost) * dt + boost

    boost = 0

pygame.init()
pygame.display.set_caption("Square's Challenge")
pygame.display.set_icon(pygame.image.load("player.png"))
        
while True:
    setup()
    controls()
                
    for object in objects:
        objects[object].draw()

        if objects[object].name == "obstacle" or objects[object].name == "goal":
            collision(objects[object])
          
        if objects[object].name == "obstacle":
            motion(objects[object])

    pygame.display.flip()
    dt = clock.tick(60) / 1000
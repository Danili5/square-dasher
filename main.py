import pygame
import math
from tkinter import messagebox

class Object:
    def __init__(self, name, x_position, y_position):
        self.name = name
        self.x_position = x_position
        self.y_position = y_position
        self.image = pygame.image.load(name + ".png")

    def draw(self):
        environment["screen"].blit(self.image, (self.x_position, self.y_position))

environment = {
    "screen": pygame.display.set_mode((750, 750)),
    "clock": pygame.time.Clock(),
    "degrees": 3,
    "size": 100,
    "dt": 0,
}

status = {
    "hearts": 3,
    "boost": 0,
    "WIDTH": environment["screen"].get_size()[0],
    "HEIGHT": environment["screen"].get_size()[1],
}

objects = {
    "player": Object("player", status["WIDTH"] / 2 - 50, 0),
    "goal": Object("goal", status["WIDTH"] / 2 - 50, status["HEIGHT"] / 2 + 250),
}

for i in range(3):
    objects["heart_" + str(i + 1)] = Object("heart", i * 25, 0)
    objects["obstacle_" + str(i + 1)] = Object("obstacle", status["WIDTH"] / 2 + i * 200, status["HEIGHT"] / 4 + i * 200)

def collision(object):
    if object.name == "obstacle" or object.name == "goal":
                if abs(objects["player"].x_position - object.x_position) < environment["size"] and abs(objects["player"].y_position - object.y_position) < environment["size"]:
                    if object.name == "obstacle":
                        status["hearts"] -= 1
                        objects["heart_" + str(status["hearts"] + 1)].x_position = -100

                        objects["player"].x_position = (status["WIDTH"] / 2) - 50
                        objects["player"].y_position = 0
                
                        if status["hearts"] == 0:
                            objects["heart_1"].x_position = -100
                            messagebox.showinfo("Game Over!", "Out of Tries!")
                            raise SystemExit
                    else:
                        messagebox.showinfo("Victory!", "You have made it to the goal point Congrats!")
                        objects["player"].x_position = (status["WIDTH"] / 2) - 50
                        objects["player"].y_position = 0

                        return True

def setup():
    environment["screen"].fill("white")

    for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit

def motion(object):
    environment["degrees"] += 1

    if environment["degrees"] >= 365:
        environment["degrees"] = 0

    object.x_position += math.cos(math.radians(environment["degrees"])) * 5
    object.y_position += math.sin(math.radians(environment["degrees"])) * 5

def controls():    
    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE]:
            status["boost"] = 20
    if keys[pygame.K_w]:
        if objects["player"].y_position > 0:
            objects["player"].y_position -= (300 + status["boost"]) * environment["dt"] + status["boost"]
    if keys[pygame.K_s]:
        if objects["player"].y_position + environment["size"] < status["HEIGHT"]:
            objects["player"].y_position += (300 + status["boost"]) * environment["dt"] + status["boost"]
    if keys[pygame.K_a]:
        if objects["player"].x_position > 0:
            objects["player"].x_position -= (300 + status["boost"]) * environment["dt"] + status["boost"]
    if keys[pygame.K_d]:
        if objects["player"].x_position + environment["size"] < status["WIDTH"]: 
            objects["player"].x_position += (300 + status["boost"]) * environment["dt"] + status["boost"]

    status["boost"] = 0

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
    environment["dt"] = environment["clock"].tick(60) / 1000
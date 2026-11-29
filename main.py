import pygame
import math
from tkinter import messagebox

pygame.init()
pygame.display.set_caption("Square's Challenge")
pygame.display.set_icon(pygame.image.load("player.png"))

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
    "font": pygame.font.Font("freesansbold.ttf", 32),
    "size": 100,
    "dt": 0,
}

environment["WIDTH"] = environment["screen"].get_size()[0]
environment["HEIGHT"] = environment["screen"].get_size()[1]

status = {
    "hearts": 3,
    "boost": 0,
    "boost_potential": 3,
    "stars": 0,
    "game": 0
}

objects = {
    "player": Object("player", environment["WIDTH"] / 2 - 50, 0),
    "goal": Object("goal", environment["WIDTH"] / 2 - 50, environment["HEIGHT"] / 2 + 250),
    "heart": Object("heart", 0, 0),
    "energy": Object("energy", 0, 50),
    "star": Object("star", 0, 100),
}

for i in range(3):
    objects["obstacle_" + str(i + 1)] = Object("obstacle", environment["WIDTH"] / 2 + i * 200, environment["HEIGHT"] / 4 + i * 200)

def text(status, object):
    if type(status) is float:
        status = round(status, 2)

    extra = ""

    if object.name == "heart" or object.name == "energy":
        extra = " / 3"
    
    environment["screen"].blit(environment["font"].render(str(status) + extra, True, "red"), (object.x_position + 50, object.y_position + 10))

def collision(object):
    if object.name == "obstacle" or object.name == "goal":
        if abs(objects["player"].x_position - object.x_position) < environment["size"] and abs(objects["player"].y_position - object.y_position) < environment["size"]:
            if object.name == "obstacle":
                status["hearts"] -= 1

                objects["player"].x_position = (environment["WIDTH"] / 2) - 50
                objects["player"].y_position = 0
        
                if status["hearts"] == 0:
                    status["game"] = 1
            else:
                messagebox.showinfo("Victory!", "You have made it to the goal point Congrats!")
                objects["player"].x_position = (environment["WIDTH"] / 2) - 50
                objects["player"].y_position = 0

                return True

def setup(part):
    if part == 1:
        environment["screen"].fill("white")

        for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    raise SystemExit

        if status["game"] == 1:
            text(status["hearts"], objects["heart"])
            messagebox.showinfo("Game Over!", "Out of Hearts!")
            raise SystemExit
                        
    else:
        pygame.display.flip()
        environment["dt"] = environment["clock"].tick(60) / 1000

def motion(object):
    environment["degrees"] += 1

    if environment["degrees"] >= 365:
        environment["degrees"] = 0

    object.x_position += math.cos(math.radians(environment["degrees"])) * 5
    object.y_position += math.sin(math.radians(environment["degrees"])) * 5

def controls():    
    keys = pygame.key.get_pressed()
    if keys[pygame.K_SPACE]:
            if status["boost_potential"] > 0:
                status["boost"] = 20

    if keys[pygame.K_w]:
        if objects["player"].y_position > 0:
            objects["player"].y_position -= (300 + status["boost"]) * environment["dt"] + status["boost"]

            if status["boost"] > 0:
                status["boost_potential"] -= environment["dt"]
    if keys[pygame.K_s]:
        if objects["player"].y_position + environment["size"] < environment["HEIGHT"]:
            objects["player"].y_position += (300 + status["boost"]) * environment["dt"] + status["boost"]

            if status["boost"] > 0:
                status["boost_potential"] -= environment["dt"]
    if keys[pygame.K_a]:
        if objects["player"].x_position > 0:
            objects["player"].x_position -= (300 + status["boost"]) * environment["dt"] + status["boost"]

            if status["boost"] > 0:
                status["boost_potential"] -= environment["dt"]
    if keys[pygame.K_d]:
        if objects["player"].x_position + environment["size"] < environment["WIDTH"]: 
            objects["player"].x_position += (300 + status["boost"]) * environment["dt"] + status["boost"]

            if status["boost"] > 0:
                status["boost_potential"] -= environment["dt"]

    status["boost"] = 0
    text(status["boost_potential"], objects["energy"])
        
while True:
    setup(1)
    controls()
                
    for object in objects:
        objects[object].draw()

        if objects[object].name == "heart":
            text(status["hearts"], objects[object])

        if objects[object].name == "obstacle" or objects[object].name == "goal":
            collision(objects[object])
            
            if objects[object].name == "obstacle":
                motion(objects[object])

    setup(2)
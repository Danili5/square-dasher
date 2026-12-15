import tkinter
import pygame
import sys
import os

def _resource_path(path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = "."

    return os.path.join(base_path, path)

# pygame.init()
# pygame.display.set_caption("Square's Challenge")
# pygame.display.set_icon(pygame.image.load(resource_path("assets/player.png")))



















class Game:
    def __init__(self, title, icon):
        pygame.init()
        pygame.display.set_caption(title)
        pygame.display.set_icon(pygame.image.load(_resource_path(icon)))

        self.screen = pygame.display.set_mode((pygame.display.Info().current_w, pygame.display.Info().current_h))        
        self.clock = pygame.time.Clock()
        self.dt = 0

    def run(self):
        while True:
            self.screen.fill("white")

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        return
            
            pygame.display.flip()
            self.dt = self.clock.tick(60) / 1000

if __name__ == "__main__":         
    Game("Square's Challenge", "assets/player.png").run()





















# class Entity():
#     def __init__(self, name, x_position, y_position):
#         self.image = pygame.image.load(resource_path(f"assets/{name}.png"))
#         self.x_position = x_position
#         self.y_position = y_position

#     def place():
#         pass

# class Dynamic_Entity(Entity):
#     pass    

# class Object:
#     def __init__(self, name, x_position, y_position, hit = 0, type = 0):
#         self.name = name
#         self.x_position = x_position
#         self.y_position = y_position
#         self.image = pygame.image.load(resource_path(f"assets/{name}.png"))
#         self.hit = hit
#         self.type = type

#     def draw(self):
#         environment["screen"].blit(self.image, (self.x_position, self.y_position))

# environment = {
#     "screen": pygame.display.set_mode((750, 750)),
#     "clock": pygame.time.Clock(),
#     "degrees": 3,
#     "font": pygame.font.Font("freesansbold.ttf", 32),
#     "size": 100,
#     "dt": 0,
# }

# environment["WIDTH"] = environment["screen"].get_size()[0]
# environment["HEIGHT"] = environment["screen"].get_size()[1]

# status = {
#     "hearts": 3,
#     "boost": 0,
#     "boost_potential": 3,
#     "stars": 0,
#     "arrows": 3,
#     "fire": 0,
#     "game": 0
# }

# objects = {
#     "player": Object("player", environment["WIDTH"] / 2 - 50, 0),
#     "goal": Object("goal", environment["WIDTH"] / 2 - 50, environment["HEIGHT"] / 2 + 250),
#     "heart": Object("heart", 0, 0),
#     "energy": Object("energy", 0, 50),
#     "arrow": Object("arrow", 0, 100),
#     "arrow_to_fire": Object("arrow", -100, -100),
#     "star": Object("star", 0, 150),
# }

# for i in range(5):
#     objects["obstacle_" + str(i + 1)] = Object("obstacle", environment["WIDTH"] / 2 + i * 200, environment["HEIGHT"] / 4 + i * 200, 0, 0)
#     objects["obstacle_" + str(i + 5)] = Object("obstacle", i * 100, 135 * i, 0, 1)


# def text(status, object):
#     if type(status) is float:
#         status = round(status, 2)


#     extra = ""

#     if object.name == "heart" or object.name == "energy":
#         extra = " / 3"
#     elif object.name == "arrow":
#         extra = " / 10"
    
#     environment["screen"].blit(environment["font"].render(str(status) + extra, True, "red"), (object.x_position + 50, object.y_position + 10))

# def collision(object):
#     if object.name == "obstacle" or object.name == "goal":
#         if object.name == "obstacle":
#             if status["fire"] == 1:
#                 if abs(objects["arrow_to_fire"].x_position - object.x_position) < 50 and abs(objects["arrow_to_fire"].y_position - object.y_position) < 50:
#                     object.hit = 1

#         if abs(objects["player"].x_position - object.x_position) < environment["size"] and abs(objects["player"].y_position - object.y_position) < environment["size"]:
#             if object.name == "obstacle":
#                 status["hearts"] -= 1

#                 objects["player"].x_position = (environment["WIDTH"] / 2) - 50
#                 objects["player"].y_position = 0
        
#                 if status["hearts"] == 0:
#                     status["game"] = 1
#             else:
#                 messagebox.showinfo("Victory!", "You have made it to the goal point Congrats!")
#                 objects["player"].x_position = (environment["WIDTH"] / 2) - 50
#                 objects["player"].y_position = 0

#                 return True

# while True:
#     environment["screen"].fill("white")

#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             pygame.quit()
#             raise SystemExit
                    
#     pygame.display.flip()
#     environment["dt"] = environment["clock"].tick(60) / 1000

# def setup(part):
#     if part == 1:
#         environment["screen"].fill("white")

#         for event in pygame.event.get():
#                 if event.type == pygame.QUIT:
#                     pygame.quit()
#                     raise SystemExit

#         if status["game"] == 1:
#             text(status["hearts"], objects["heart"])
#             messagebox.showinfo("Game Over!", "Out of Hearts!")
#             raise SystemExit
                        
#     else:
#         pygame.display.flip()
#         environment["dt"] = environment["clock"].tick(60) / 1000

# def motion(object):
#     if object.hit == 1:
#         object.x_position = -1000
#     else:
#         environment["degrees"] += 1
        
#         if environment["degrees"] >= 365:
#             environment["degrees"] = 0

#         if object.type == 0:
#             object.x_position += math.cos(math.radians(environment["degrees"])) * 10
#             object.y_position += math.sin(math.radians(environment["degrees"])) * 10
#         elif object.type == 1:
#             object.x_position += math.cos(math.radians(environment["degrees"])) * -10
#             object.y_position += math.sin(math.radians(environment["degrees"])) * -10

#     if status["fire"] == 1:
#         objects["arrow_to_fire"].y_position += 10 

#     if objects["arrow_to_fire"].y_position > environment["HEIGHT"]:
#         reset()

# def reset():
#     objects["arrow_to_fire"].x_position = -100
#     objects["arrow_to_fire"].y_position = -100
                
#     status["fire"] = 0

# def controls():    
#     keys = pygame.key.get_pressed()
#     if keys[pygame.K_SPACE]:
#             if status["boost_potential"] > 0:
#                 status["boost"] = 20

#     if keys[pygame.K_w]:
#         if objects["player"].y_position > 0:
#             objects["player"].y_position -= (300 + status["boost"]) * environment["dt"] + status["boost"]

#             if status["boost"] > 0:
#                 status["boost_potential"] -= environment["dt"]
#     if keys[pygame.K_s]:
#         if objects["player"].y_position + environment["size"] < environment["HEIGHT"]:
#             objects["player"].y_position += (300 + status["boost"]) * environment["dt"] + status["boost"]

#             if status["boost"] > 0:
#                 status["boost_potential"] -= environment["dt"]
#     if keys[pygame.K_a]:
#         if objects["player"].x_position > 0:
#             objects["player"].x_position -= (300 + status["boost"]) * environment["dt"] + status["boost"]

#             if status["boost"] > 0:
#                 status["boost_potential"] -= environment["dt"]
#     if keys[pygame.K_d]:
#         if objects["player"].x_position + environment["size"] < environment["WIDTH"]: 
#             objects["player"].x_position += (300 + status["boost"]) * environment["dt"] + status["boost"]

#             if status["boost"] > 0:
#                 status["boost_potential"] -= environment["dt"]
#     if keys[pygame.K_r]:
#         if status["fire"] == 0 and status["arrows"] > 0:
#             objects["arrow_to_fire"].x_position = objects["player"].x_position + 25
#             objects["arrow_to_fire"].y_position = objects["player"].y_position + 100
#             status["arrows"] -= 1
            
#             status["fire"] = 1

#     status["boost"] = 0
#     text(status["boost_potential"], objects["energy"])
        
# while True:
#     setup(1)
#     controls()
                
#     for object in objects:
#         objects[object].draw()

#         if objects[object].name == "heart":
#             text(status["hearts"], objects[object])

#         if objects[object].name == "obstacle" or objects[object].name == "goal":
#             collision(objects[object])
#             text(status["arrows"], objects["arrow"])

            
#             if objects[object].name == "obstacle":
#                 motion(objects[object])

#     setup(2)
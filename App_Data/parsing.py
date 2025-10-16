from App_Data.plantsettings import PlantSettings
from App_Data.modules import math, random

class Parser():
    def __init__(self, plant_settings:PlantSettings):
        self.angle_symbols:list = ["-","+"]
        self.branch_symbols:list = ["[","]"]
        self.lines = []
        self.branch_stack = []
        self.plant_settings:PlantSettings = plant_settings
        self.x, self.y = self.plant_settings.root
        self.angle = self.plant_settings.start_angle
        self.frame = self.plant_settings.frame
        self.movement_speed = self.plant_settings.movmement_speed

    def parse_plant(self):
        for character in self.plant_settings.plant_sequence:
            if character == "F":
                self.forward(draw=True)
            elif character == "f":
                self.forward_without_drawing()
            elif character in self.angle_symbols:
                self.angle_growth(character)
            elif character in self.branch_symbols:
                self.branch_growth(character)
        return self.lines

    def forward(self, draw:bool):
        start_x, start_y = self.x, self.y
        local_angle = self.branch_angle_offset()
        forward_angle = self.angle + local_angle
        new_x = start_x + (self.plant_settings.length * math.cos(math.radians(forward_angle)))
        new_y = start_y + (self.plant_settings.length * math.sin(math.radians(forward_angle)))
        if draw:
            self.lines.append( ((start_x, start_y), (new_x, new_y)) )
        self.x, self.y = new_x, new_y

    def forward_without_drawing(self):
        self.forward(False)

    def branch_growth(self, character):
        if character == "[":
            self.branch_stack.append((self.x, self.y, self.angle))
        if character == "]":
            self.x, self.y, self.angle = self.branch_stack.pop()


    def angle_growth(self, direction:str):
        if direction == "-":
            self.angle -= self.plant_settings.angle_delta
        elif direction == "+":
            self.angle += self.plant_settings.angle_delta
    
    def branch_angle_offset(self):
        depth = len(self.branch_stack)
        frame = self.frame
        speed = self.movement_speed * (1 ** depth)
        amplitude = 20 / (1 + depth)
        return amplitude * math.sin(frame * speed + depth)

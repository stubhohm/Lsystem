from App_Data.constants import HEIGHT, WIDTH
from App_Data.modules import math
from App_Data.parsing import Parser, PlantSettings
from App_Data.LindemeyerSettings import Lsystem

class Plant():
    def __init__(self, depth):
        self.system_settings = Lsystem()
        self.animation_frame = 0
        self.depth = depth
        self.set_starting_conditions()

    def draw_plant(self):
        self.animate_plant()
        self.fully_grow_plant()
        return self.parse_plant()

    def set_starting_conditions(self):
        self.set_rules(self.system_settings.system_rules)
        self.starting_axiom:str = self.system_settings.starting_axiom
        self.set_current_structure(self.system_settings.starting_axiom)
        self.starting_length:int = self.system_settings.branch_length * ((10 - self.depth) / 10)
        self.set_length(self.starting_length)
        self.start_max_generations = self.system_settings.total_generations
        self.set_generations(self.start_max_generations)
        self.initial_growth_angle = self.system_settings.branch_angle
        self.amplitude = self.system_settings.amplitude
        self.movement_rate = 1 / (self.system_settings.movement_rate * 10)
        self.cycle_length = int((2 * math.pi) / self.movement_rate)
        self.set_growth_angle(self.initial_growth_angle)
        self.root_coordinate = self.system_settings.root_coordinate
        self.root_angle = self.system_settings.root_angle
        self.growth_cycle = 0

    def set_rules(self, rules:dict={}):
        if not rules:
            self.rules:dict = {
                "A" : "AB",
                "B" : "A"
            }
        else:
            self.rules = rules

    def set_generations(self, new_value:int):
        self.max_generations = new_value

    def set_growth_angle(self, new_value:float):
        self.growth_angle = new_value

    def set_length(self, new_value:int):
        self.length = new_value

    def growth_generation(self):
        if self.growth_cycle == self.max_generations:
            return
        self.growth_cycle += 1
        new_plant = ""
        for character in self.current_structure:
            new_plant = new_plant + self.rules.get(character, character)
        self.set_current_structure(new_plant)

    def set_current_structure(self, new_structure:str):
        self.current_structure = new_structure

    def fully_grow_plant(self):
        while self.growth_cycle < self.max_generations:
            self.growth_generation()

    def get_plant_settings(self):
        return PlantSettings(self.root_coordinate, self.length, self.root_angle, self.growth_angle, self.current_structure, self.animation_frame, self.movement_rate)

    def parse_plant(self)->tuple:
        parser = Parser(self.get_plant_settings())
        return parser.parse_plant()

    def animate_plant(self):
        self.animation_frame = (self.animation_frame + 1) % self.cycle_length
        self.set_growth_angle(self.initial_growth_angle + self.amplitude * math.sin( self.animation_frame * self.movement_rate))

    def reset_plant(self):
        self.current_structure = self.starting_axiom
        self.growth_cycle = 0
        self.set_growth_angle(self.initial_growth_angle)
        self.set_generations(self.start_max_generations)
        self.set_current_structure(self.starting_axiom)
from App_Data.modules import pygame, sys, random
from App_Data.VisualRendering.display import Display
from App_Data.VisualRendering.drawing import Drawing
from App_Data.plant import Plant
from App_Data.LindemeyerSettings import Lsystem

class App():
    def __init__(self):
        self.sys = sys
        self.pygame = pygame
        self.pygame.init()
        self.active_display = Display()
        self.drawing = Drawing()
        self.plants:list[Plant] = []
        self.running = True
        self.system_settings = Lsystem()

    def main_loop(self):
        self.construct_plants()
        self.rasterize_plants()
        while self.running:
            for event in self.pygame.event.get():
                if event.type == self.pygame.QUIT:
                    self.close_app()
            self.animate_plant()
            self.active_display.update_window()

    def animate_plant(self):
        via_lines = self.system_settings.render_lines
        for plant in self.plants:
            ### Render via lines 
            if via_lines:
                lines = plant.draw_plant()
                for line in lines:
                    start, end = line
                    self.draw_line(start, end, plant.depth)
            else:
                self.render_plants()
            ### Render via Surfaces

    def construct_plants(self):
        for depth in range(1,self.system_settings.max_rows):
            for i in range(0,self.system_settings.max_per_row):
                self.plants.append(Plant(depth))
        self.plants = list(reversed(self.plants))

    def rasterize_plants(self):
        for plant in self.plants:
            plant.fully_grow_plant()
            plant.parse_plant()

    def render_plants(self):
        for plant in self.plants:
            self.drawing.draw_branch(self.active_display.get_surface(), plant.root_branch)

    def draw_line(self, start=(10,10), stop=(50,50), depth:float=1.0):
        self.drawing.draw_line(self.active_display.get_surface(), start, stop, depth)

    def close_app(self):
        self.running = False
        self.active_display.terminate_window()
        self.pygame.quit()
        self.sys.exit()
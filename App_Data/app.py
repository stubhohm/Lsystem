from App_Data.modules import pygame, sys
from App_Data.VisualRendering.display import Display
from App_Data.VisualRendering.drawing import Drawing
from App_Data.plant import Plant

class App():
    def __init__(self):
        self.sys = sys
        self.pygame = pygame
        self.pygame.init()
        self.active_display = Display()
        self.drawing = Drawing()
        self.plant = Plant(1)
        self.running = True

    def main_loop(self):
        while self.running:
            for event in self.pygame.event.get():
                if event.type == self.pygame.QUIT:
                    self.close_app()
            self.animate_plant()
            self.active_display.update_window()

    def animate_plant(self):
        lines = self.plant.draw_plant()
        for line in lines:
            start, end = line
            self.draw_line(start, end, self.plant.depth)

    def draw_line(self, start=(10,10), stop=(50,50), depth:float=1.0):
        self.drawing.draw_line(self.active_display.get_surface(), start, stop, depth)

    def close_app(self):
        self.running = False
        self.active_display.terminate_window()
        self.pygame.quit()
        self.sys.exit()
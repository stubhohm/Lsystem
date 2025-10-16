from App_Data.modules import pygame
from App_Data.constants import FPS, HEIGHT, WIDTH, BACKGROUND_COLOR, APP_CAPTION

class Display():
    def __init__(self):
        self.height = HEIGHT
        self.width = WIDTH
        self.background_color = BACKGROUND_COLOR
        self.fps = FPS
        self.create_window()

    def create_window(self):
        pygame.display.init()
        self.display = pygame.display
        self.display.set_mode(size=(WIDTH, HEIGHT))
        self.display.set_caption(APP_CAPTION)
        self.update_window()

    def get_surface(self):
        return self.display.get_surface()

    def update_window(self):
        self.display.flip()
        self.get_surface().fill(self.background_color)

    def terminate_window(self):
        pygame.display.quit()
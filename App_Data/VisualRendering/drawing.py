from App_Data.modules import pygame
from App_Data.constants import LINE_COLOR, BACKGROUND_COLOR


class Drawing():
    def __init__(self):
        self.line_color = LINE_COLOR
        self.background = BACKGROUND_COLOR
        self.draw = pygame.draw

    def blend_colors(self, depth):
        c1 = self.background
        c2 = self.line_color
        t = 1/depth
        r = int(c1[0] + (c2[0] - c1[0]) * t)
        g = int(c1[1] + (c2[1] - c1[1]) * t)
        b = int(c1[2] + (c2[2] - c1[2]) * t)
        return (r,g,b)

    def draw_line(self, surface, start, end, depth):
        color = self.blend_colors(depth)
        self.draw.line(surface, color, start, end, 2)
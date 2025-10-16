from App_Data.modules import pygame
from App_Data.constants import LINE_COLOR, BACKGROUND_COLOR, WHITE
from App_Data.LindemeyerSettings import Lsystem


class Drawing():
    def __init__(self):
        self.line_color = LINE_COLOR
        self.background = BACKGROUND_COLOR
        self.draw = pygame.draw
        self.surface = pygame.Surface
        self.DEBUG = Lsystem().debug

    def blend_colors(self, depth):
        c1 = self.background
        c2 = self.line_color
        t = 1/depth
        r = int(c1[0] + (c2[0] - c1[0]) * t)
        g = int(c1[1] + (c2[1] - c1[1]) * t)
        b = int(c1[2] + (c2[2] - c1[2]) * t)
        return (r,g,b)
    
    def draw_branch(self, screen, branch):
        x, y = branch.pos
        origin_on_surface = (-branch.offset[0], -branch.offset[1])

        if branch.surf:
            # Rotate around branch center
            rotated = pygame.transform.rotate(branch.surf, branch.angle)
            rotated_rect = rotated.get_rect(center=(x - origin_on_surface[0], y - origin_on_surface[1]))
            screen.blit(rotated, rotated_rect.topleft)

            if self.DEBUG:
                # Draw debug outline *on the screen*, not the branch surface
                self.draw.rect(
                    screen,
                    (255, 0, 0),
                    rotated_rect,
                    1
                )
                self.draw.circle(
                    screen,
                    WHITE,
                    branch.pos,
                    5
                )
                for child in branch.children:
                    self.draw.circle(
                        screen,
                        (0, (branch.depth*20), 255),
                        child.pos,
                        8
                    )


        # Draw children recursively
        for child in branch.children:
            self.draw_branch(screen, child)

    def generate_surface(self, width, height):
        return self.surface((width, height), pygame.SRCALPHA)

    def draw_line(self, surface, start, end, depth):
        color = self.blend_colors(depth)
        self.draw.line(surface, color, start, end, 2)
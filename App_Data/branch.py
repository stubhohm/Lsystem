from App_Data.VisualRendering.drawing import Drawing
from App_Data.constants import HEIGHT, WIDTH

class Branch:
    def __init__(self, plant_depth:int = 1, depth:int=0):
        self.drawing = Drawing()
        self.lines = []
        self.depth = depth
        self.plant_depth = 1
        self.children = []
        self.angle = 0  # current sway angle
        self.parent = self  # optional parent
        self.pos = (0, 0)  # position relative to parent
        self.surf = self.drawing.generate_surface(2,2)
    
    def create_surface(self):
        depth, lines = self.plant_depth, self.lines
        if not lines:
            self.surf = self.drawing.generate_surface(2, 2)
            self.offset = (0, 0)
            return

        # Use the first line's start as the origin
        origin_x, origin_y = lines[0][0]

        # Compute bounding box relative to origin
        all_x = [x - origin_x for line in lines for x, y in line]
        all_y = [y - origin_y for line in lines for x, y in line]
        min_x, max_x = min(all_x), max(all_x)
        min_y, max_y = min(all_y), max(all_y)
        width = int(max_x - min_x) + 2
        height = int(max_y - min_y) + 2

        # Create surface
        surf = self.drawing.generate_surface(width=width, height=height)

        # Draw lines relative to origin
        for (x1, y1), (x2, y2) in lines:
            self.drawing.draw_line(
                surf,
                (x1 - origin_x - min_x, y1 - origin_y - min_y),
                (x2 - origin_x - min_x, y2 - origin_y - min_y),
                depth
            )

        self.surf = surf
        self.offset = (min_x, min_y)  # optional, keep for reference
    
    def add_child(self, branch, relative_pos):
        branch.parent = self
        branch.pos = relative_pos
        self.children.append(branch)

    def finalize_branches(self):
        self.create_surface()
        for child in self.children:
            child.finalize_branches()

    def print_branch_tree(self, depth=0):
        print("  " * depth + f"Branch: {len(self.lines)} lines, {len(self.children)} children")
        for child in self.children:
            child.print_branch_tree(depth + 1)

        
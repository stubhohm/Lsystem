from App_Data.constants import HEIGHT, WIDTH

class Lsystem():
    def __init__(self):
        self.debug = True
        self.render_lines = False
        self.starting_axiom = "X"
        self.system_rules = {
                "X" :"F[-X][+X]"
            }
        self.total_generations = 3
        self.movement_rate = 20
        self.branch_angle = 20.0
        self.amplitude = 6
        self.branch_length = 100.0
        self.root_angle = -90.0
        self.root_coordinate = (WIDTH / 2, HEIGHT)
from App_Data.constants import HEIGHT, WIDTH

class Lsystem():
    def __init__(self):
        self.starting_axiom = "F"
        self.system_rules = {
                "F" :"FF-[-F+F+F]+[+F-F-F]"
            }
        self.total_generations = 4
        self.movement_rate = 30
        self.branch_angle = 20.0
        self.amplitude = 6
        self.branch_length = 10.0
        self.root_angle = -90.0
        self.root_coordinate = (WIDTH / 2, HEIGHT * 7 / 8)
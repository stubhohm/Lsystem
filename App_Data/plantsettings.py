class PlantSettings():
    def __init__(self, root, length, start_angle, angle_delta, plant_sequence, frame, movement_speed, plant_depth):
        self.root:tuple = root
        self.length = length
        self.start_angle = start_angle
        self.angle_delta = angle_delta
        self.plant_sequence = plant_sequence
        self.frame = frame
        self.movmement_speed = movement_speed
        self.plant_depth = plant_depth
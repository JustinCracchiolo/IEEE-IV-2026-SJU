from MovementModel.MovementModel import MovementModel

import random

class AccelerationModel(
    MovementModel
):

    def __init__(
        self,
        min_accel=0.5,
        max_accel=2.0
    ):

        self.name = "acceleration"

        self.min_accel = min_accel
        self.max_accel = max_accel

    def update(
        self,
        vehicle,
        dt
    ):

        vehicle.a_x = random.uniform(
            self.min_accel,
            self.max_accel
        )

        vehicle.a_y = 0.0
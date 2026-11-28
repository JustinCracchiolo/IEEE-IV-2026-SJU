from MovementModel.MovementModel import MovementModel
import random

class BrakingModel(
    MovementModel
):

    def __init__(
        self,
        min_brake=-4.0,
        max_brake=-1.0
    ):

        self.name = "braking"

        self.min_brake = min_brake
        self.max_brake = max_brake

    def update(
        self,
        vehicle,
        dt
    ):

        vehicle.a_x = random.uniform(
            self.min_brake,
            self.max_brake
        )

        vehicle.a_y = 0.0
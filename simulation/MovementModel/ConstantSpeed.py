from MovementModel.MovementModel import MovementModel

class ConstantSpeedModel(
    MovementModel
):

    def __init__(self):

        self.name = "constant_speed"

    def update(
        self,
        vehicle,
        dt
    ):

        vehicle.a_x = 0.0
        vehicle.a_y = 0.0
from Algorithms.ValidityAlgorithms import ValidityAlgorithm

class AdaptiveAoIAlgorithm(
    ValidityAlgorithm
):

    def __init__(self):

        self.name = "Adaptive AoI"

        self.age_limits = {

            "constant_speed": 0.50,

            "acceleration": 0.25,

            "braking": 0.20,

            "lane_change": 0.10
        }

    def calculate_aoi(
        self,
        message,
        current_time
    ):

        return (
            current_time
            - message.timestamp
        )

    def accept(
        self,
        message,
        current_time
    ):

        aoi = self.calculate_aoi(
            message,
            current_time
        )

        threshold = (
            self.age_limits[
                message.movement_type
            ]
        )

        return aoi <= threshold
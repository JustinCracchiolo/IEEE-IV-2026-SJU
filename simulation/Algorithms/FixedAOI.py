from Algorithms.ValidityAlgorithms import ValidityAlgorithm
from Communication.message import Message

class FixedAoI(
    ValidityAlgorithm
):

    def __init__(
        self,
        threshold_seconds
    ):

        self.threshold = (
            threshold_seconds
        )

        self.name = (
            f"Fixed AoI "
            f"({threshold_seconds}s)"
        )

    def calculate_aoi(
        self,
        message,
        current_time
    ):

        return (
            current_time
            - message.timestamp
        )

    def accept_message(
        self,
        message,
        current_time
    ):

        aoi = self.calculate_aoi(
            message,
            current_time
        )

        return (
            aoi
            <= self.threshold
        )
from Algorithms.ValidityAlgorithms import ValidityAlgorithm
from Communication.message import Message

class NoFilterAlgorithm(
    ValidityAlgorithm
):

    def __init__(self):

        self.name = "No Filter"

    def accept_message(
        self,
        message,
        current_time
    ):

        return True
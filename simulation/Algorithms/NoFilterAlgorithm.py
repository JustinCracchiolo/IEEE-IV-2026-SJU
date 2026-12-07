from Algorithms.ValidityAlgorithms import ValidityAlgorithm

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
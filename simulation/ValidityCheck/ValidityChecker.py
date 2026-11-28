import math

class ValidityEvaluator:

    def __init__(self):
        pass

#---------------------------------------------------

    def calculate_error(self, predicted_x, predicted_y, true_x, true_y):
        
        return math.sqrt(
            (predicted_x - true_x) ** 2
            +
            (predicted_y - true_y) ** 2
        )

#---------------------------------------------------

    def is_valid(self,error,threshold):
        return error <= threshold

#---------------------------------------------------

    def evaluate(self, predicted_x, predicted_y,true_x,true_y,threshold):

        error = self.calculate_error(
            predicted_x,
            predicted_y,
            true_x,
            true_y
        )

        return {
            "error": error,
            "valid": (
                error <= threshold
            )
        }

#---------------------------------------------------

    def evaluate_all_thresholds(
        self,
        predicted_x,
        predicted_y,
        true_x,
        true_y
    ):

        thresholds = [
            0.5,
            1.0,
            1.5,
            2.0
        ]

        error = self.calculate_error(
            predicted_x,
            predicted_y,
            true_x,
            true_y
        )

        results = {}

        for threshold in thresholds:

            results[threshold] = (
                error <= threshold
            )

        return {
            "error": error,
            "results": results
        }

#---------------------------------------------------
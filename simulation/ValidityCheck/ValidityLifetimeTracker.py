class ValidityLifetimeTracker:

    def __init__(
        self,
        threshold
    ):

        self.threshold = threshold

    def calculate_lifetime(
        self,
        age_error_pairs
    ):

        for age, error in age_error_pairs:

            if error > self.threshold:
                return age

        return age_error_pairs[-1][0]

    def first_invalid_time(
        self,
        age_error_pairs
    ):

        for age, error in age_error_pairs:

            if error > self.threshold:
                return age

        return None

    def lifetime_error(
        self,
        predicted_lifetime,
        actual_lifetime
    ):

        return abs(
            predicted_lifetime
            -
            actual_lifetime
        )
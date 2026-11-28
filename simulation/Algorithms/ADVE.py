from scipy.stats import norm
from Algorithms.ValidityAlgorithms import ValidityAlgorithm

class ADVEAlgorithm(
    ValidityAlgorithm
):

    def __init__(
        self,
        validity_threshold,
        probability_threshold=0.95,
        process_noise=0.5
    ):

        self.name = "ADVE"

        self.validity_threshold = (
            validity_threshold
        )

        self.probability_threshold = (
            probability_threshold
        )

        self.process_noise = (
            process_noise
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

    def estimate_position_variance(
        self,
        message,
        age
    ):

        sigma_p = (
            message.pos_uncertainty
        )

        sigma_v = (
            message.vel_uncertainty
        )

        sigma_a = (
            self.process_noise
        )

        variance = (
            sigma_p**2
            +
            age**2 * sigma_v**2
            +
            0.25 * age**4 * sigma_a**2
        )

        return variance

    def estimate_validity_probability(
        self,
        variance
    ):

        sigma = variance**0.5

        threshold = (
            self.validity_threshold
        )

        return (

            norm.cdf(
                threshold,
                loc=0,
                scale=sigma
            )

            -

            norm.cdf(
                -threshold,
                loc=0,
                scale=sigma
            )

        )

    def accept(
        self,
        message,
        current_time
    ):

        age = self.calculate_aoi(
            message,
            current_time
        )

        variance = (
            self.estimate_position_variance(
                message,
                age
            )
        )

        probability = (
            self.estimate_validity_probability(
                variance
            )
        )

        return (
            probability
            >=
            self.probability_threshold
        )
from scipy.stats import norm
from Algorithms.ValidityAlgorithms import ValidityAlgorithm
from Communication.message import Message

# ==========================ADVE Algorithm Class=======================
"""
Adaptive Data Validity Estimation (ADVE) Algorithm.

Instead of using a fixed age threshold, this algorithm estimates
the probability that a received observation remains valid.

The validity estimate is based on:
    - Observation age (AoI)
    - Position uncertainty
    - Velocity uncertainty
    - Future motion uncertainty

A message is accepted if the estimated probability that the
position error remains within the acceptable threshold is
greater than or equal to the probability threshold.
"""
# ===================================================================

class ADVEAlgorithm(
    ValidityAlgorithm
):

    # =====================Constructor for ADVE==============================
    #
    # Parameters:
    # - validity_threshold:
    #       Maximum acceptable position prediction error (meters)
    #
    # - probability_threshold:
    #       Minimum probability required for a message to be
    #       considered valid
    #
    # - process_noise:
    #       Estimated uncertainty caused by future vehicle motion
    #
    # Returns:
    # - None
    # ======================================================================
    def __init__(
        self,
        validity_threshold,
        probability_threshold=0.95,
        process_noise=0.5
    ):

        self.name = "ADVE"

        self.validity_threshold = (validity_threshold)

        self.probability_threshold = (probability_threshold)

        self.process_noise = (process_noise)


    # =====================Calculate Age of Information======================
    #
    # Computes the Age of Information (AoI) for a received message.
    #
    # AoI = Current Time - Message Generation Time
    #
    # Parameters:
    # - message: received vehicle message
    # - current_time: current simulation time
    #
    # Returns:
    # - Age of Information (seconds)
    # ======================================================================
    def calculate_aoi(
        self,
        message,
        current_time
    ):

        return (current_time - message.timestamp)

    # =====================Estimate Position Variance========================
    #
    # Estimates uncertainty in a vehicle's predicted position.
    #
    # Variance is calculated using:
    #   - Reported position uncertainty
    #   - Reported velocity uncertainty
    #   - Estimated future motion uncertainty (process noise)
    #
    # Formula:
    #
    # variance =
    #     σ_position²
    #     + age² * σ_velocity²
    #     + 0.25 * age⁴ * σ_acceleration²
    #
    # Parameters:
    # - message: received vehicle message
    # - age: age of information
    #
    # Returns:
    # - Estimated position variance
    # ======================================================================
    def estimate_position_variance(
        self,
        message,
        age
    ):

        sigma_p = (message.pos_uncertainty)

        sigma_v = (message.vel_uncertainty)

        sigma_a = (self.process_noise)

        variance = (sigma_p**2 + age**2 * sigma_v**2 + 0.25 * age**4 * sigma_a**2)

        return variance

    # =================Estimate Observation Validity Probability============
    #
    # Uses a Gaussian distribution to estimate the probability that
    # the true position error remains within the acceptable validity
    # threshold.
    #
    # The probability is calculated using the cumulative distribution
    # function (CDF) of the normal distribution.
    #
    # Parameters:
    # - variance: estimated position variance
    #
    # Returns:
    # - Probability that the observation remains valid
    # ======================================================================
    def estimate_validity_probability(
        self,
        variance
    ):

        sigma = variance**0.5

        threshold = (self.validity_threshold)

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

    # =====================ADVE Acceptance Decision=========================
    #
    # Determines whether a received message should be accepted.
    #
    # Process:
    # 1. Calculate message AoI.
    # 2. Estimate future position variance.
    # 3. Estimate probability that the observation remains valid.
    # 4. Compare probability against the minimum required threshold.
    #
    # Decision Rule:
    #
    #     Accept if:
    #
    #         P(valid) >= probability_threshold
    #
    # Parameters:
    # - message: received vehicle message
    # - current_time: current simulation time
    #
    # Returns:
    # - True  -> accept message
    # - False -> reject message
    # ======================================================================
    def accept_message(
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
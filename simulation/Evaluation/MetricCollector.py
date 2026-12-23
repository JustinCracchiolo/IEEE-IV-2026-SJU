import math
import statistics
# ==========================Metric Collector Class=======================

"""
Class for collecting all the data from the simulation
"""
# =========================================================================

class MetricsCollector:

    def __init__(self):
        """
        Stores metrics for a single simulation run.
        """

        # AOI values
        self.aoi_values = []

        # Position errors
        self.errors = []

        # Ground truth validity counts
        self.valid_observations = 0
        self.invalid_observations = 0

        # Algorithm performance
        self.stale_accepts = 0
        self.valid_rejections = 0

        # Validity lifetimes
        self.validity_lifetimes = []

        # Lifetime prediction errors
        self.lifetime_errors = []

        # Computational overhead
        self.decision_times = []

    # ==========================Record AoI and Error========================
    # Description:
    # - Records the age of a received observation and its prediction error.
    # - Used to generate AoI vs. position error graphs.
     
    # Parameters:
    # - aoi: Age of Information in seconds
    # - error: Euclidean position prediction error in meters

    # Returns:
    # - None
    # ======================================================================

    def record_aoi_error(self, aoi, error):
        self.aoi_values.append(aoi)
        self.errors.append(error)

    # =====================================================
    # Error Metrics
    # =====================================================

    def record_error(self, error):
        """
        Record position prediction error.
        """
        self.errors.append(error)

    def average_position_error(self):
        if not self.errors:
            return 0.0

        return sum(self.errors) / len(self.errors)

    # =====================================================
    # Algorithm Performance Metrics
    # =====================================================

    def record_decision(
        self,
        actual_valid,
        accepted
    ):
        """
        actual_valid:
            True if the observation was actually valid
            according to the ground truth.

        accepted:
            True if the algorithm accepted it.
        """

        if actual_valid:
            self.valid_observations += 1
        else:
            self.invalid_observations += 1

        # Stale data accepted
        if not actual_valid and accepted:
            self.stale_accepts += 1

        # Valid data rejected
        if actual_valid and not accepted:
            self.valid_rejections += 1

    
    def stale_acceptance_rate(self):

        if self.invalid_observations == 0:
            return None

        return (
            self.stale_accepts
            / self.invalid_observations
        )

    def valid_rejection_rate(self):

        if self.valid_observations == 0:
            return None

        return (
            self.valid_rejections
            / self.valid_observations
        )

    # =====================================================
    # Validity Lifetime Metrics
    # =====================================================

    def record_validity_lifetime(
        self,
        lifetime
    ):
        """
        Store actual validity lifetime.
        """
        self.validity_lifetimes.append(
            lifetime
        )

    def average_validity_lifetime(self):

        if not self.validity_lifetimes:
            return 0.0

        return (
            sum(self.validity_lifetimes)
            /
            len(self.validity_lifetimes)
        )

    # =====================================================
    # Lifetime Estimation Error
    # =====================================================

    def record_lifetime_error(
        self,
        predicted_lifetime,
        actual_lifetime
    ):

        error = abs(
            predicted_lifetime
            -
            actual_lifetime
        )

        self.lifetime_errors.append(
            error
        )

    def average_lifetime_error(self):

        if not self.lifetime_errors:
            return 0.0

        return (
            sum(self.lifetime_errors)
            /
            len(self.lifetime_errors)
        )

    # =====================================================
    # Computational Overhead
    # =====================================================

    def record_decision_time(
        self,
        decision_time
    ):
        """
        Store execution time of one
        algorithm decision.
        """
        self.decision_times.append(
            decision_time
        )

    def average_decision_time(self):

        if not self.decision_times:
            return 0.0

        return (
            sum(self.decision_times)
            /
            len(self.decision_times)
        )

    # =====================================================
    # Confidence Interval
    # =====================================================

    def confidence_interval_95(
        self,
        data
    ):

        if len(data) < 2:
            return (0.0, 0.0)

        mean = statistics.mean(data)

        std = statistics.stdev(data)

        margin = (
            1.96
            * std
            / math.sqrt(len(data))
        )

        return (
            mean - margin,
            mean + margin
        )

    # =====================================================
    # Summary Report
    # =====================================================

    def get_summary(self):

        avg_error = (
            self.average_position_error()
        )

        avg_lifetime = (
            self.average_validity_lifetime()
        )

        stale_rate = (
            self.stale_acceptance_rate()
        )

        rejection_rate = (
            self.valid_rejection_rate()
        )

        avg_lifetime_error = (
            self.average_lifetime_error()
        )

        avg_decision_time = (
            self.average_decision_time()
        )

        error_ci = (
            self.confidence_interval_95(
                self.errors
            )
        )

        lifetime_ci = (
            self.confidence_interval_95(
                self.validity_lifetimes
            )
        )

        return {

            "average_position_error":
                avg_error,

            "average_position_error_ci":
                error_ci,

            "average_validity_lifetime":
                avg_lifetime,

            "average_validity_lifetime_ci":
                lifetime_ci,

            "stale_acceptance_rate":
                stale_rate,

            "valid_rejection_rate":
                rejection_rate,

            "average_lifetime_error":
                avg_lifetime_error,

            "average_decision_time":
                avg_decision_time,

            "valid_observations":
                self.valid_observations,

            "invalid_observations":
                self.invalid_observations
        }
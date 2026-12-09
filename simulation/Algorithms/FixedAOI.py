from Algorithms.ValidityAlgorithms import ValidityAlgorithm
from Communication.message import Message

# ==========================Fixed AOI Algorithm Class=======================
"""
Fixed AOI Algorithm.

A message is accepted if it's age is less than a threshold
    - T = 100 ms 
    - T = 200 ms 
    - T = 500 ms
"""

"""
Contents:
    - constructor 
    - accept message
"""
# ===================================================================
class FixedAoI(ValidityAlgorithm):

    # =====================Constructor for Fixed AOI==============================
        #
        # Parameters:
        # - threshold_seconds: Maximum acceptable age of a message

        # Returns:
        # - None
    # ======================================================================

    def __init__(self,threshold_seconds):

        self.threshold = (threshold_seconds)

        self.name = (
            f"Fixed AoI "
            f"({threshold_seconds}s)"
        )

    # =====================Accept Message for Fixed AOI==============================
        # Description: Calculates aoi and determines wheter message should be accepted
        # Parameters:
        # - message: Message from a vehicle
        # - current_time

        # Returns:
        # - True/False
    # ======================================================================

    def accept_message(self, message, current_time):

        aoi = message.get_aoi(current_time)

        return (aoi <= self.threshold)
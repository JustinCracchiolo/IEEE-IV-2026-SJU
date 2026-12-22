from Algorithms.ValidityAlgorithms import ValidityAlgorithm
from Communication.message import Message
# ==========================Adaptive AOI Class=======================

"""
Use different age limits based on observed movement (constant speed, acceleration,
braking, lane change). Document the policy; tune using calibration scenarios only.
"""

"""
Contents:
    - constructor
    - accept message 
"""
# ===================================================================

class AdaptiveAoIAlgorithm(ValidityAlgorithm):

    #=====================Constructor for Adaptive AOI=================================
        # Returns:
        # - dict of age limits for 4 different kind of movement models
    #=================================================================================

    def __init__(self):

        self.name = "Adaptive AoI"

        # age limits for different kinds of movement. CAN BE FINE TUNED
        self.age_limits = {

            "constant_speed": 0.50,

            "acceleration": 0.25,

            "braking": 0.20,

            "lane_change": 0.10
        }

    # =======================Accept message method==============================
        # Description:
        # - Determines if AdaptiveAOI model will accept a message based on its age
    
        # Parameters:
        # - message: of type Message
        # - current_time

        # Return:
        # - True or False
    # ===========================================================================
    def accept_message(self,message,current_time):

        aoi = message.get_aoi(current_time)

        threshold = (self.age_limits[message.movement_model])

        return aoi <= threshold
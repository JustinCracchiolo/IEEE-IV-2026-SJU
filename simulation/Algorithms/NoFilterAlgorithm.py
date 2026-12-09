from Algorithms.ValidityAlgorithms import ValidityAlgorithm
from Communication.message import Message

# ==========================No filter Algorithm Class=======================
"""
No filter Algorithm.

All messages are accepted regardless of age
"""

"""
Contents:
    - constructor
    - accept message 
"""
# ===========================================================================

class NoFilterAlgorithm(ValidityAlgorithm):

    # =====================Constructor for No filter==============================
        #
        # Parameters:
        # - None
    
        # Returns:
        # - None
    # =============================================================================
    def __init__(self):

        self.name = "No Filter"

    # =====================Accept Message for No filter==============================
        # Description: always accepts message (returns true)

        # Parameters 
        # - message
        # - current_time 
        # Note: the parameters are not used for this implementation
    
        # Returns:
        # - True
    # ======================================================================
    def accept_message(self, message, current_time):
        return True
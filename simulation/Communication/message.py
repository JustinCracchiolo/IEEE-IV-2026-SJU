# ==========================Message Class=======================

"""
Creates a message object that vehicles will use to communicate over the network
"""

"""
Contents:
    - constructor
    - get AOI
    - to dictionary
    - stringify
"""
# ===================================================================

class Message:

    #=====================Constructor for Message=================================
        # Parameters:
        # - object_id: from vehicle class 
        # - pos_x
        # - pos_y
        # - v_x
        # - v_y 
        # - a_x 
        # - a_y 
        # - timestamp: time message was created
        # - pos_uncertainty
        # - vel_uncertainty
        # - movement_model
         
        # Returns:
        # - NONE
    #================================================================================= 
    def __init__(self, object_id, pos_x, pos_y, v_x, v_y, a_x, a_y,timestamp,
                 pos_uncertainty, vel_uncertainty, movement_model):
        
        self.object_id = object_id

        self.pos_x = pos_x
        self.pos_y = pos_y

        self.v_x = v_x
        self.v_y = v_y

        self.a_x = a_x
        self.a_y = a_y

        self.timestamp = timestamp

        self.pos_uncertainty = pos_uncertainty
        self.vel_uncertainty = vel_uncertainty

        self.movement_model = movement_model

    #=====================Get Age of Information=====================================
        # Parameters:
        # - current_time

        # Returns:
        # - age of the message
    #=================================================================================

    def get_aoi(self, current_time):

        return (current_time - self.timestamp)

    #=====================Convert Message to dictionary=====================================
        # Parameters:
        # - NONE
        
        # Returns:
        # - dict of all the attributes of Message
    #=================================================================================
    def to_dict(self):

        return {

            "object_id": self.object_id,

            "pos_x": self.pos_x,
            "pos_y": self.pos_y,

            "v_x": self.v_x,
            "v_y": self.v_y,

            "a_x": self.a_x,
            "a_y": self.a_y,

            "timestamp": self.timestamp,

            "pos_uncertainty":
                self.pos_uncertainty,

            "vel_uncertainty":
                self.vel_uncertainty,

            "movement_model":
                self.movement_model
        }

    #=====================Stringify Message=====================================
        # Parameters:
        # - NONE
            
        # Returns:
        # - String of Message attributes
    #=================================================================================

    def __str__(self):

        return (
            f"Message("
            f"id={self.object_id}, "
            f"time={self.timestamp:.3f}, "
            f"x={self.pos_x:.2f}, "
            f"y={self.pos_y:.2f})"
        )
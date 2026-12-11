from Communication.message import Message as message

# ==========================PositionPredictor Class=======================

"""
Based on the information from messages over the network, predict the 
state of the that vehicle
"""

"""
Contents:
    - predict vehicle position 
    - predict vehicle state 
"""
# ===============================================================

class PositionPredictor:

    def __init__(self):
        pass

    #=========================Predict position method===========================  
        # Paramters:
        # - message: message from vehicles as type Message
        # - current_time 

        # Returns:
        # - predicted_x: x position based on message data
        # - predicted_y: y position based on message data
    # =========================================================================== 
    
    def predict_pos(self, message, current_time):
        
        age = message.get_aoi(current_time)
        
        predicted_pos_x = (message.pos_x + message.v_x * age + 0.5 * message.a_x * age**2)
        
        predicted_pos_y = (message.pos_y + message.v_y * age + 0.5 * message.a_y * age**2)
        
        return predicted_pos_x, predicted_pos_y

    # ==========================Predict state method========================================
        # Parameters: 
        # - message: message from vehicles as type Message
        # current_time

        # Returns:
        # - predicted_x: x position based on message data
        # - predicted_y: y position based on message data
        # - predicted_vx: velociity on x axis based on message data
        # - predicted_vx: velocity on y axis based on message data
    # ======================================================================================
    def predict_state(self,message,current_time):
        
        age = message.get_aoi(current_time)

        predicted_x = (
            message.pos_x
            + message.v_x * age
            + 0.5 * message.a_x * age**2
        )

        predicted_y = (
            message.pos_y
            + message.v_y * age
            + 0.5 * message.a_y * age**2
        )

        predicted_vx = (
            message.v_x
            + message.a_x * age
        )

        predicted_vy = (
            message.v_y
            + message.a_y * age
        )

        return {
            "pos_x": predicted_x,
            "pos_y": predicted_y,
            "v_x": predicted_vx,
            "v_y": predicted_vy
        }
#class that takes in data from vehicle messages and calculates metrics. To be checked against ground truth
from Communication.message import Message as message

# ==========================PositionPredictor Class=======================

"""
Returns position and velocity for vehicle based on information from message.
"""

# ===============================================================

class PositionPredictor:

    def __init__(self):
        pass

#=========================Predict position method===========================  
    # @params
    # message - message from vehicles as type Message
    # current_time of simulation 

    # @return
    # predicted_x: x position based on message data
    # predicted_y: y position based on message data
    
    def predict_pos(self, message, current_time):
        age = current_time - message.timestamp
        
        predicted_pos_x = (message.pos_x + message.v_x * age + 0.5 * message.a_x * age**2)
        
        predicted_pos_y = (message.pos_y + message.v_y * age + 0.5 * message.a_y * age**2)
        
        return predicted_pos_x, predicted_pos_y

#==========================Predict state method========================================
    # @params
    # message - message from vehicles as type Message
    # current_time of simulation 

    # @return
    # predicted_x: x position based on message data
    # predicted_y: y position based on message data
    # predicted_vx: velociity on x axis based on message data
    # predicted_vx: velocity on y axis based on message data

    def predict_state(self,message,current_time):
        
        age = self.calculate_age(
            message,
            current_time
        )

        predicted_x = (
            message.x
            + message.vx * age
            + 0.5 * message.ax * age**2
        )

        predicted_y = (
            message.y
            + message.vy * age
            + 0.5 * message.ay * age**2
        )

        predicted_vx = (
            message.vx
            + message.ax * age
        )

        predicted_vy = (
            message.vy
            + message.ay * age
        )

        return {
            "x": predicted_x,
            "y": predicted_y,
            "vx": predicted_vx,
            "vy": predicted_vy
        }
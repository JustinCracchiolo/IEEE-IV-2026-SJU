# vehicle class holds the ground truth for vehicle movement and transactions
from Communication.message import Message

# ==========================Vehicle Class=======================

"""
Vehicle class holds ground truth for vehicle position, velocity, and acceleration
It also has methods to generate messages that get sent over network to other vehicles
"""

# ===============================================================

class Vehicle:

    # =====================Constructor for Vehicle=================================

    # @params
    #  -  vehicle_id: unique identifier for each vehicle
    #  -  lane: number that corresponds to what line vehicle is in
    #  -  pos_x: vehicle position on relative x axis
    #  -  pos_y: vehicle position on relative y axis
    #  -  v_x: velocity on the relative x axis
    #  -  v_y: velocity on relative y axis
    #  -  a_x: acceleration on relative x axis
    #  -  a_y: accerleration on relative y axis
    #  -  movement_type: what vehicle movement model are we testing (one at a time):
    #               - constant speed
    #               - acceleration  
    #               - breaking
    #               - lane changing 
    # ===============================================================================
    
    def __init__(self, vehicle_id, lane, pos_x, pos_y, v_x, v_y, a_x, a_y, movement_model):
        self.vehicle_id = vehicle_id

        self.pos_x = pos_x
        self.pos_y = pos_y

        self.v_x = v_x
        self.v_y = v_y

        self.a_x = a_x
        self.a_y = a_y

        self.movement_model = movement_model

    
    # =======================Vehicle update method==============================
    # Vehicle update method

    # Each vehicle holds the "Ground truth". 
    # Vehicle updates "true" vehicle position and velocity 

    # Note: uses the constant-acceleration model to calculate x and y position independently

    # @params

    # dt: change in time since last update

    # @return 
    
    # NONE
    # ===========================================================================
    
    def update(self, dt):

        #updating vehicle x and y position 
        self.pos_x += self.v_x * dt + 0.5 * self.a_x * dt**2
        self.pos_y += self.v_y * dt + 0.5 * self.a_y * dt**2

        #updating vehicle velocity in x and y axis 
        self.v_x += self.a_x * dt
        self.v_y += self.a_y * dt

    #===============================Change Vehicle Movement Model method==============================
    # Changes the type of model the vehicle is using in simulations 
    # Options include: constant speed, acceleration, breaking, and changing lanes (found in /MovementModel/...)

    # @params 
    # dt: change in time in simulation 

    # @returns
    # NONE
    #=================================================================================================
    
    def apply_movement_model(self, dt):
        self.movement_model.update(self,dt)
    
    #=========================Genereate messages between Vehicles========================
    # Generates messages that vehicles will send over the network
    # Uses the Message class in /Communication/message.py

    # @params
    # timestamp
    # pos_uncertainty: the calculated uncertainty between actual position and calculated position 
    # vel_uncertainty: the calculated uncertainty between actual velocity and calculated velocity

    # @returns 
    # Message object with vehicle information
    #====================================================================================

    def generate_message(self, timestamp, pos_uncertainty, vel_uncertainty):

        return Message(
            object_id=self.vehicle_id,

            x=self.pos_x,
            y=self.pos_y,

            vx=self.v_x,
            vy=self.v_y,

            ax=self.a_x,
            ay=self.a_y,

            timestamp=timestamp,

            pos_uncertainty=pos_uncertainty,
            vel_uncertainty=vel_uncertainty
        )

    #=========================Get Vehicle Ground Truth==============================
    # Returns the actual ground truth of a given vehicle in dictionary

    # @returns 
    # dictionary of vehicle ground truths
    #=============================================================

    def get_ground_truth(self):

        return {
            "x": self.pos_x,
            "y": self.pos_y,

            "vx": self.v_x,
            "vy": self.v_y,

            "ax": self.a_x,
            "ay": self.a_y
        }


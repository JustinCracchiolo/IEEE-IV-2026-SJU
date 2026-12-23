from Communication.message import Message
import math
import random

# ==========================Vehicle Class=======================

"""
Represents a vehicle in the simulation.

Each Vehicle maintains the ground-truth state used for
evaluation purposes, including its true position,
velocity, and acceleration.

Vehicles can generate V2V perception messages that
contain a snapshot of their current state for use by
receiving vehicles.
"""

"""
Contents:
    - constructor 
    - update ground truth
    - change movement model 
    - generate Message
    - receive message
    - get ground truth
"""
# ===============================================================

class Vehicle:

    MIN_SPEED=15.0
    MAX_SPEED=35.0
    # ====================Constructor for Vehicle====================
    # Description: makes a new vehicle to add to simulation

    # For this simulation the x axis is forward and backwards. The y axis is left and right

    # Parameters:
    #  -  vehicle_id: unique identifier for each vehicle
    #  -  lane: number that corresponds to what line vehicle is in
    #  -  pos_x: vehicle position on relative x axis
    #  -  pos_y: vehicle position on relative y axis. It is the lane times the road width of 4 m
    #  -  v_x: velocity on the relative x axis
    #  -  v_y: velocity on relative y axis
    #  -  a_x: acceleration on relative x axis
    #  -  a_y: accerleration on relative y axis
    #  -  movement_model: what vehicle movement model are we testing (one at a time):
    #               - constant speed
    #               - acceleration  
    #               - braking
    #               - lane changing 

    # Return:
    # - NONE
    # =====================================================================
    
    def __init__(self, vehicle_id, lane, pos_x, pos_y, v_x, v_y, a_x, a_y, movement_model):
        
        self.vehicle_id = vehicle_id

        self.pos_x = pos_x
        self.pos_y = lane * 4

        self.v_x = v_x
        self.v_y = v_y

        self.a_x = a_x
        self.a_y = a_y

        self.movement_model = movement_model

        self.lane = lane

        #holds messages that a vehicle recieves
        # vehicle id => message
        self.received_messages = {}

    
    # =======================Vehicle update method==============================
    # Description: Update the vehicles true position and velcoity (ground truth)
    # Note: uses the constant-acceleration model to calculate x and y position independently

    # Parameters:
    # - dt: change in time since last update

    # Returns:
    # - NONE
    # ===========================================================================
    
    def update(self, dt):

        # Calculate longitudinal velocity after acceleration
        new_v_x = self.v_x + self.a_x * dt
        
        # Enforce speed limits
        new_v_x = max(self.MIN_SPEED, min(self.MAX_SPEED, new_v_x))
        
        # Use average velocity over the time step
        self.pos_x += (self.v_x + new_v_x) / 2 * dt
        
        self.v_x = new_v_x
        
        # Update lateral movement
        self.pos_y += (self.v_y * dt + 0.5 * self.a_y * dt**2)
        
        self.v_y += self.a_y * dt

    #===============================Change Vehicle Movement Model method==============================
    
    # Description:
    # - Calls the given movement_model to do something
    # - Options include: constant speed, acceleration, breaking, and changing lanes (found in /MovementModel/...)

    # Parameters: 
    # - dt: change in time in simulation 

    # Returns:
    # - NONE
    #=================================================================================================
    
    def apply_movement_model(self, dt, nearby_vehicles = None):
        self.movement_model.update(self,dt, nearby_vehicles)
    
    #=========================Genereate messages between Vehicles========================
    
    # Description:
    # - Generates messages that vehicles will send over the network
    # - Uses the Message class in /Communication/message.py

    # Parameters: 
    # - timestamp
    # - pos_uncertainty: the calculated uncertainty between actual position and calculated position 
    # - vel_uncertainty: the calculated uncertainty between actual velocity and calculated velocity

    # Returns:  
    # - Message object with vehicle information
    #====================================================================================

    def generate_message(self, timestamp, pos_uncertainty, vel_uncertainty):

        return Message(
            object_id=self.vehicle_id,
            
            pos_x=random.gauss(self.pos_x,pos_uncertainty),
            
            pos_y=random.gauss(self.pos_y,pos_uncertainty),
            
            v_x=random.gauss(self.v_x,vel_uncertainty),
            
            v_y=random.gauss(self.v_y,vel_uncertainty),
            
            a_x=self.a_x,
            a_y=self.a_y,

            timestamp=timestamp,

            pos_uncertainty=pos_uncertainty,
            vel_uncertainty=vel_uncertainty,

            movement_model = self.movement_model.name
        )

    #=========================Receive message from Vehicles========================
        
        # Description:
        # - If a message is to be accepted by a vehicle based on the algorithm, it will do in the dict 
    
        # Parameters: 
        # - message
    
        # Returns:  
        # - NONE
    #====================================================================================

    #Because of delays, always take a newer observation over an older one
    def receive_message(self, message):
        previous = self.received_messages.get(message.object_id)
        
        if (previous is None or message.timestamp > previous.timestamp):
            self.received_messages[message.object_id] = message

    
    #=========================Get Vehicle Ground Truth==============================
    # Description: Returns the actual ground truth of a given vehicle in dictionary

    #Returns: 
    # - dictionary of vehicle ground truths
    #===============================================================================

    def get_ground_truth(self):

        return {
            "x": self.pos_x,
            "y": self.pos_y,

            "vx": self.v_x,
            "vy": self.v_y,

            "ax": self.a_x,
            "ay": self.a_y
        }


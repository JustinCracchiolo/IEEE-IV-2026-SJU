from MovementModel.MovementModel import MovementModel

import random

# ==========================Acceleration Model Class=======================

"""
Simulates vehicles accerlerating (RIGHT NOW ONLY IN X AXIS)
"""

"""
Contents:
    - constructor
    - update acceleration
"""
# ==========================================================================
class AccelerationModel(MovementModel):
     
    # ==========================Acceleration Consturctor=======================
    
        # Description: Set the parameters for min and max acceleration
    
        # Parameters:
        # - min_accel 
        # - max_accel 
    
        # Return:
        # - None
    # ==========================================================================
    def __init__(self, min_accel=0.5, max_accel=2.0):
        self.name = "acceleration"

        self.min_accel = min_accel
        self.max_accel = max_accel

    # ==========================Update Acceleration============================
        
        # Description: Update a vehicles acceleration
        
        # Parameters:
        # - vehicle: target vehicle
        # - dt: change in time
        
        # Return:
        # - None
    # =========================================================================
    def update(self,vehicle,dt, nearby_vehicles = None):

        vehicle.a_x = random.uniform(self.min_accel,self.max_accel)

        vehicle.a_y = 0.0
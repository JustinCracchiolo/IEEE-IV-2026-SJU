from MovementModel.MovementModel import MovementModel
import random

# ==========================Braking Model Class=======================

"""
Simulates vehicles breaking
"""

"""
Contents:
    - constructor
    - update braking
"""
# ==========================================================================

class BrakingModel(MovementModel):

    # ==========================Breaking Consturctor=======================
        
        # Description: Set the parameters for min and max brake
        
        # Parameters:
        # - min_brake 
        # - max_brake 
        
        # Return:
        # - None
    # ==========================================================================
    def __init__(self, min_brake=-4.0, max_brake=-1.0): #MIN AND MAX BREAK CAN BE CHANGED

        self.name = "braking"

        self.min_brake = min_brake
        self.max_brake = max_brake

    # ==========================Braking Update=======================
            
        # Description: Set the parameters for min and max braking (negative acceleration)
            
        # Parameters:
        # - min_accel 
        # - max_accel 
            
        # Return:
        # - None
    # ==========================================================================
    def update(self, vehicle, dt, nearby_vehicles = None):

        vehicle.a_x = random.uniform(self.min_brake,self.max_brake)

        vehicle.a_y = 0.0
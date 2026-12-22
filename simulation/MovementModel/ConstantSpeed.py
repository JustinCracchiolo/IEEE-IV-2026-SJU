from MovementModel.MovementModel import MovementModel
# ==========================Constant Speed Model Class=======================

"""
Simulates vehicle with constant speed (zero acceleration)
"""

"""
Contents:
    - constructor
    - update vehicle acceleration (acceleration = 0)
"""
# ==========================================================================
class ConstantSpeedModel(MovementModel):

    # ==========================Constant Speed Consturctor=======================
            
        # Description: Set the mode for constant speed
            
        # Parameters:
        # - None
            
        # Return:
        # - None
    # ==========================================================================
    def __init__(self):

        self.name = "constant_speed"

    # ==========================Constant Speed Update=======================
                
        # Description: Set the mode for constant speed
                
        # Parameters:
        # - vehicle: target vehicle
        # - dt: change in time 
        
        # Return:
        # - None
    # ==========================================================================    
    def update(self,vehicle,dt, nearby_vehicles = None):

        vehicle.a_x = 0.0
        vehicle.a_y = 0.0
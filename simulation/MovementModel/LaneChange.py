from MovementModel.MovementModel import MovementModel
# ==========================Lane Change Model Class=======================

"""
Simulates vehicle changing lanes
"""

"""
Contents:
    - constructor
    - update vehicle speed to change lanes
"""
# ==========================================================================
class LaneChangeModel(MovementModel):

    # ==========================Lane Change Consturctor=======================
                
        # Description: Set the mode for changing lanes
                
        # Parameters:
        # - target_lane: lane you want vehicle to go to
        # - lateral_speed: speed that vehicle will change lanes
                
        # Return:
        # - None
    # ==========================================================================
    def __init__(self,target_lane,lateral_speed=2.0):

        self.name = "lane_change"

        self.target_lane = target_lane

        self.lateral_speed = lateral_speed

     # ==========================Update vehicle to change lanes=======================
                
            # Description: Change the lane the vehicle is currently in
                
            # Parameters:
            # - vehicle: target vehicle
            # - dt: change in time
                
            # Return:
            # - None
    # ==========================================================================
    def update(self,vehicle,dt):

        #under a three lane system
        lane_y = {
            1: 0.0,
            2: 4.0,
            3: 8.0
        }
        
        target_y = lane_y[self.target_lane]
        
        if vehicle.pos_y < target_y:
            vehicle.v_y = (self.lateral_speed)
        elif vehicle.pos_y > target_y:
            vehicle.v_y = (-self.lateral_speed)
        else:
            vehicle.v_y = 0
            vehicle.lane = (self.target_lane)
            
        vehicle.a_y = 0
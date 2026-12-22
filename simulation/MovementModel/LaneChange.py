from MovementModel.MovementModel import MovementModel
# ==========================Lane Change Model Class=======================

"""
Simulates vehicle changing lanes
"""

"""
Contents:
    - constructor
    - update vehicle speed to change lanes (right now uses constant speed and does not accelerate)
"""
# ==========================================================================
class LaneChangeModel(MovementModel):

     # ==========================Lane Change Consturctor=======================
            
        # Description: Intialize lane changing
            
        # Parameters:
        # - lateral_speed: speed at which you change lanes (currently at constant speed) 
            
        # Return:
        # - None
    # ==========================================================================

    def __init__(self, lateral_speed=2.0):

        self.name = "lane_change"
        self.lateral_speed = lateral_speed
        self.target_lane = None

    # ==========================Lane Change Update=======================
                    
        # Description: Detect nearby vehicles and dynamically make lane change
                    
        # Parameters:
        # - vehicle: target vehicle to make lane change
        # - dt: change in time 
        # - nearby_vehicles: to store vehicles in proximity to vehicle making lane change
            
        # Return:
        # - None
    # ==========================================================================  
    def update(self, vehicle, dt, nearby_vehicles=None):

        if nearby_vehicles is None:
            nearby_vehicles = []

        # Decide whether to change lanes
        if self.target_lane is None:

            vehicle.v_y = 0.0
            vehicle.a_y = 0.0

            #check other vehicles to avoid collisions
            for other in nearby_vehicles:

                # Slower vehicle ahead in same lane
                if (other.lane == vehicle.lane and 0 < other.pos_x - vehicle.pos_x < 50 and other.v_x < vehicle.v_x):

                    # Check adjacent lanes
                    for lane in [vehicle.lane - 1, vehicle.lane + 1]:

                        #three lane simulation; don't go out of bounds
                        if not 1 <= lane <= 3:
                            continue

                        # Check whether lane is clear. Can't be within certain distance to merge
                        clear = all(other_vehicle.lane != lane or abs(other_vehicle.pos_x - vehicle.pos_x) >= 20
                                    for other_vehicle in nearby_vehicles
                        )

                        if clear:
                            self.target_lane = lane
                            break

                    if self.target_lane is not None:
                        break

        # Execute lane change
        if self.target_lane is not None:

            target_y = 4 * self.target_lane

            direction = (1 if target_y > vehicle.pos_y else -1)

            remaining_distance = abs(target_y - vehicle.pos_y)

            # Prevent overshooting the lane center
            vehicle.v_y = (
                direction
                * min(
                    self.lateral_speed,
                    remaining_distance / dt
                )
            )

            vehicle.a_y = 0.0

            # Lane change completes on the next position update
            if remaining_distance <= self.lateral_speed * dt:

                vehicle.lane = self.target_lane
                self.target_lane = None
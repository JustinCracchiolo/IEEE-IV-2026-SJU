from MovementModel.MovementModel import MovementModel

class LaneChangeModel(
    MovementModel
):

    def __init__(
        self,
        target_lane,
        lateral_speed=2.0
    ):

        self.name = "lane_change"

        self.target_lane = target_lane

        self.lateral_speed = lateral_speed

    def update(self,vehicle,dt):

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
# class for message communication between vehicles
# constructor for Message 

class Message:

#---------------------------------------------

# @params
   
# object_id: vehicle id  
# pos_x: vehicle position on relative x axis 
# pos_y: vehicle position on relative y axis
# v_x: vehicle velocity on relative x axis 
# v_y: vehicle velocity on relative y axis
# a_x: vehicle acceleration on relative x axis 
# a_y: vehicle acceleration on relative y axis
# timestamp
# pos_std: uncertainty in position 
# vel_std: uncertainty in velocity
    
    def __init__(
        self,
        object_id,
        pos_x,
        pos_y,
        v_x,
        v_y,
        a_x,
        a_y,
        timestamp,
        pos_std,
        vel_std
    ):

        self.object_id = object_id

        self.pos_x = pos_x
        self.pos_y = pos_y

        self.v_x = v_x
        self.v_y = v_y

        self.a_x = a_x
        self.a_y = a_y

        self.timestamp = timestamp

        self.pos_uncertainty = pos_std
        self.vel_uncertainty = vel_std


#--------------------------------------------------------------------
# Gets the age of information based on the current time and the timestamp
    
    def get_aoi(self, current_time):
        return current_time - self.timestamp

#--------------------------------------------------------------------
# Gets the Message in object notation so it's easier to read and can be put into CSV file

    def to_object(self):
        
        return {
            "object_id": self.object_id,
            
            "pos_x": self.pos_x,
            "pos_y": self.pos_y,
            
            "v_x": self.v_x,
            "v_y": self.v_y,
            
            "a_x": self.a_x,
            "a_y": self.a_y,
            
            "timestamp": self.timestamp,
            
            "pos_std": self.pos_std,
            "vel_std": self.vel_std
        }
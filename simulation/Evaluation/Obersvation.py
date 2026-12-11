# ==========================Observation Class=======================

"""
An observation object will hold important attributes that are needed to plot our data
- message 
- aoi
- predicted_x
- predicted_y
- error (euclidian)
- valid (T/F)
"""
# =========================================================================

class Observation:

    def __init__(self,message,aoi,predicted_x,predicted_y,error,valid):

        self.message = message

        self.aoi = aoi

        self.predicted_x = predicted_x
        self.predicted_y = predicted_y

        self.error = error

        self.valid = valid
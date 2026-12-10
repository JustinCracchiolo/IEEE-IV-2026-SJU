import csv
import os
# ==========================CSV Logger Class=======================

"""
Class for setting up csv files
"""
# =========================================================================

class CSVLogger:

    def __init__(self,filename):
        self.filename = filename

    #=============================================================

    def initialize(self):

        with open(self.filename, mode="w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([

                "run_id",

                "vehicle_id",

                "algorithm",

                "movement_type",

                "aoi",

                "delay",

                "packet_loss",

                "prediction_error",

                "valid",

                "accepted",

                "position_threshold"

            ])
    #=====================================================================================

    def log_observation(self,run_id,vehicle_id,algorithm,movement_type,aoi,delay,packet_loss,
                        prediction_error, valid,accepted, threshold):

        with open(self.filename,mode="a",newline="") as file:

            writer = csv.writer(file)

            writer.writerow([

                run_id,

                vehicle_id,

                algorithm,

                movement_type,

                aoi,

                delay,

                packet_loss,

                prediction_error,

                valid,

                accepted,

                threshold

            ])

    #==============================================================================================

    def exists(self):

        return os.path.exists(
            self.filename
        )
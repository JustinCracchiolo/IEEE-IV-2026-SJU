import random

from Vehicle.vehicle import Vehicle

from Communication.network import Network

from Evaluation.PositionPredictor import PositionPredictor

from Evaluation.ValidityEvaluator import ValidityEvaluator

from MovementModel.Acceleration import AccelerationModel

from MovementModel.Braking import BrakingModel

from MovementModel.ConstantSpeed import ConstantSpeedModel

from MovementModel.LaneChange import LaneChangeModel

from Algorithms.NoFilterAlgorithm import NoFilterAlgorithm

from Algorithms.FixedAOI import FixedAoI

from Algorithms.AdaptiveAOI import AdaptiveAoIAlgorithm

from Algorithms.ADVE import ADVEAlgorithm

from Evaluation.MetricCollector import MetricsCollector

from Evaluation.plot_results import (
    plot_aoi_vs_error,
    plot_algorithm_comparison
)

# ==========================Main Class=======================

"""
This is the file you run to start the simulation
For a certain number of lanes each with a width of 4 m
"""
# ==========================================================================

from ExperimentRunner import (ExperimentRunner)


def main():

    #this guarantees you get the same results everytime you run simulation
    RANDOM_SEED = 42

    random.seed(RANDOM_SEED)

    #Make vehicles to use during simulation
    #Each vehicle is assigned a movement model. These should be the same for all vehicles
    vehicles = [

        # Vehicle 1: Constant speed
        Vehicle(
            vehicle_id=1,
            lane=1,
            pos_x=0,
            pos_y=4,
            v_x=25,
            v_y=0,
            a_x=0,
            a_y=0,
            movement_model=ConstantSpeedModel()
        ),

        # Vehicle 2: Acceleration
        Vehicle(
            vehicle_id=2,
            lane=2,
            pos_x=30,
            pos_y=8,
            v_x=20,
            v_y=0,
            a_x=0,
            a_y=0,
            movement_model=AccelerationModel()
        ),

        # Vehicle 3: Braking
        Vehicle(
            vehicle_id=3,
            lane=3,
            pos_x=60,
            pos_y=12,
            v_x=30,
            v_y=0,
            a_x=0,
            a_y=0,
            movement_model=BrakingModel()
        ),

        # Vehicle 4: Lane changing
        Vehicle(
            vehicle_id=4,
            lane=1,
            pos_x=80,
            pos_y=4,
            v_x=28,
            v_y=0,
            a_x=0,
            a_y=0,
            movement_model=LaneChangeModel()
        )
    ]

    #Making a network.
    #Communcation delay for this simulation is between 20-500 ms
    #Packet loss can be changed here for the entire simulation
    network = Network(delay_min=0.02, delay_max=0.50, packet_loss=0.00 #TO CHANGE [0, 0.05, 0.10, 0.20]
    )

    predictor = PositionPredictor()

    evaluator = ValidityEvaluator()


    #This array contains all the algorithms you want to run in the simulation
    #Options include: NoFilterAlgorithm, ADVE, FixedAOI, and AdaptiveAOI 
    algorithms = [
        NoFilterAlgorithm(),
        FixedAoI(0.1),
        AdaptiveAoIAlgorithm(),
        ADVEAlgorithm(0.5)
    ]

    #Make metric collector for each algorithm
    metrics_collectors = {algorithm.name: MetricsCollector() for algorithm in algorithms}

    #Make metric collector for each movement model
    movement_metrics = {
        "constant_speed": MetricsCollector(),
        "acceleration": MetricsCollector(),
        "braking": MetricsCollector(),
        "lane_change": MetricsCollector()
    }

    #Simulation time is the total time the simulation is run which can be changed
    runner = ExperimentRunner(vehicles=vehicles, network=network, predictor=predictor, evaluator=evaluator,
                              algorithms=algorithms, dt=0.1, simulation_time=10, metrics_collector=metrics_collectors, 
                              movement_metrics=movement_metrics
    )

    runner.run()
    plot_aoi_vs_error(movement_metrics)
    plot_algorithm_comparison(metrics_collectors)

#Automatic start 
if __name__ == "__main__":
    main()
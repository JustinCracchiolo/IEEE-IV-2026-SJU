from Vehicle.vehicle import Vehicle

from Communication.network import Network

from Evaluation.PositionPredictor import PositionPredictor

from Evaluation.ValidityEvaluator import ValidityEvaluator

from MovementModel.Acceleration import AccelerationModel

from Algorithms.NoFilterAlgorithm import NoFilterAlgorithm

from Algorithms.FixedAOI import FixedAoI

# ==========================Main Class=======================

"""
This is the file you run to start the simulation
"""
# ==========================================================================

from ExperimentRunner import (
    ExperimentRunner
)


def main():

    vehicles = [

        Vehicle(
            vehicle_id=1,

            lane=1,

            pos_x=0,

            pos_y=0,

            v_x=20,

            v_y=0,

            a_x=0,

            a_y=0,

            movement_model=
                AccelerationModel()
        ),

        Vehicle(
            vehicle_id=2,

            lane=2,

            pos_x=100,

            pos_y=4,

            v_x=25,

            v_y=0,

            a_x=0,

            a_y=0,

            movement_model=
                AccelerationModel()
        )

    ]

    network = Network(

        delay_min=0.02,

        delay_max=0.50,

        packet_loss=0.05

    )

    predictor = PositionPredictor()

    evaluator = ValidityEvaluator()

    algorithms = [

        NoFilterAlgorithm(),

        FixedAoI(0.10)

    ]

    runner = ExperimentRunner(

        vehicles=vehicles,

        network=network,

        predictor=predictor,

        evaluator=evaluator,

        algorithms=algorithms,

        dt=0.1,

        simulation_time=10

    )

    runner.run()


if __name__ == "__main__":
    main()
from Communication.message import Message
from Communication.network import Network
from Vehicle.vehicle import Vehicle 
# ==========================Experiment Runner Class=======================

"""
Running the simulations 
Stores all vehicles in the simulation
Makes a network
"""
# ==========================================================================

class ExperimentRunner:

    def __init__(self,vehicles,network,predictor,evaluator,algorithms, dt, simulation_time, metrics_collector):

        self.vehicles = vehicles

        self.network = network

        self.predictor = predictor

        self.evaluator = evaluator

        self.algorithms = algorithms

        self.dt = dt

        self.simulation_time = simulation_time

        self.metrics_collector = metrics_collector

    
    # ==================================================
    # Find a vehicle by ID
    # ==================================================
    def find_vehicle(self, vehicle_id):

        for vehicle in self.vehicles:

            if vehicle.vehicle_id == vehicle_id:
                return vehicle

        return None

    # ==================================================
    # Main Simulation Loop
    # ==================================================
    def run(self):

        current_time = 0.0

        while current_time < self.simulation_time:

            # ------------------------------------------
            # Update all vehicles
            # ------------------------------------------
            for vehicle in self.vehicles:

                #Take the movement_model and do its action on the vehicle
                vehicle.apply_movement_model(self.dt) 

                #Update vehicle ground truth based on movement model
                vehicle.update(self.dt)

            # ------------------------------------------
            # Generate and send messages
            # ------------------------------------------
            for vehicle in self.vehicles:
                #Vehicle sends message over the network. There is a pos and vel uncertainty that can be changed
                message = (
                    vehicle.generate_message(
                        timestamp=current_time,

                        pos_uncertainty=0.5, #TO BE CHANGED

                        vel_uncertainty=0.2 #TO BE CHANGED
                    )
                )

                self.network.send(
                    message,
                    current_time
                )

            # ------------------------------------------
            # Get delivered messages
            # ------------------------------------------
            delivered_messages = (
                self.network.delivered_messages(
                    current_time
                )
            )

            # ------------------------------------------
            # Process delivered messages
            # ------------------------------------------
            for message, delay in delivered_messages:

                #get vehicle that delivered message
                source_vehicle = (
                    self.find_vehicle(
                        message.object_id
                    )
                )

                if source_vehicle is None:
                    continue

                # ----------------------
                # Ground Truth
                # ----------------------
                truth = (
                    source_vehicle
                    .get_ground_truth()
                )

                # ----------------------
                # Prediction
                # ----------------------
                pred_x, pred_y = (
                    self.predictor
                    .predict_pos(
                        message,
                        current_time
                    )
                )

                # ----------------------
                # Error / Validity
                # ----------------------
                result = (
                    self.evaluator.evaluate(
                        pred_x,
                        pred_y,

                        truth["x"],
                        truth["y"],

                        1.0
                    )
                )

                # ----------------------
                # Print information
                # ----------------------
                print()

                print(
                    f"Vehicle: "
                    f"{message.object_id}"
                )

                print(
                    f"AoI: "
                    f"{message.get_aoi(current_time):.3f}"
                )

                print(
                    f"Delay: "
                    f"{delay:.3f}"
                )

                print(
                    f"Error: "
                    f"{result['error']:.3f}"
                )

                print(
                    f"Valid: "
                    f"{result['valid']}"
                )

                # ----------------------
                # Run Algorithms
                # ----------------------
                for algorithm in self.algorithms:

                    accepted = (

                        algorithm
                        .accept_message(
                            message,
                            current_time
                        )

                    )

                    metrics = self.metrics_collectors[algorithm.name]
                    
                    metrics.record_error(result["error"])
                    
                    metrics.record_decision(actual_valid=result["valid"], accepted=accepted)

                    print(

                        f"{algorithm.name}: "
                        f"{accepted}"

                    )

            current_time += self.dt
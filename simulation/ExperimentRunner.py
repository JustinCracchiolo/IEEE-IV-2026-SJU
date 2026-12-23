from Communication.message import Message
from Communication.network import Network
from Vehicle.vehicle import Vehicle 
import math
# ==========================Experiment Runner Class=======================

"""
Running the simulations 
Go until the end of simulation time
Use the movement model to update each vehicles position
Determine is messages should be sent via algorithm 
"""
# ==========================================================================

class ExperimentRunner:

    #NOTE: communication range is the max distance to which a vehicle will receive a message from another vehicle. 
    #NOTE: detection range is the max distance to which a changing lane vehicle will detect other vehicles
    #NOTE: message_frequency is how often a vehicle generates a message in HZ. 
    def __init__(self,vehicles,network,predictor,evaluator,algorithms, dt, simulation_time, 
                 metrics_collector, movement_metrics, communication_range = 300, detection_range = 100, message_frequency = 10):

        self.vehicles = vehicles

        self.network = network

        self.predictor = predictor

        self.evaluator = evaluator

        self.algorithms = algorithms

        self.dt = dt

        self.simulation_time = simulation_time

        self.metrics_collector = metrics_collector

        self.movement_metrics = movement_metrics

        self.communication_range = communication_range #CAN BE CHANGED

        self.detection_range = detection_range #CAN BE CHANGED

        self.message_interval = 1.0/message_frequency #CAN BE CHANGED
    
    # ==================================================
    # Find a vehicle by ID
    # ==================================================
    def find_vehicle(self, vehicle_id):

        for vehicle in self.vehicles:

            if vehicle.vehicle_id == vehicle_id:
                return vehicle

        return None

    # ==================================================
    # Calculate distance between vehicles and see if the range is valid
    # Used for both lane changing model and sending messages
    # ==================================================
    # MaxDistance can be used for both lane changing model and sending messages model
    def is_nearby(self, sender, receiver, maxDistance):
        
        distance = math.sqrt(
            (sender.pos_x - receiver.pos_x)**2
            +
            (sender.pos_y - receiver.pos_y)**2
        )
        
        return distance <= maxDistance
    
    # ==================================================
    # Main Simulation Loop
    # ==================================================
    def run(self):

        current_time = 0.0
        next_message_time = 0.0

        while current_time < self.simulation_time:

            # ------------------------------------------
            # Update all vehicles
            # ------------------------------------------
            for vehicle in self.vehicles:

                #nearby_vehicles is use for lane changing model
                #it checks for nearby vehicles for each vehicle at a given snapshot
                #it does this by using the set detection_range
                nearby_vehicles = [other for other in self.vehicles if 
                                   (other.vehicle_id != vehicle.vehicle_id and self.is_nearby(vehicle,other,self.detection_range))
                ]

                #Take the movement_model and do its action on the vehicle
                vehicle.apply_movement_model(self.dt) 

                #Update vehicle ground truth based on movement model
                vehicle.update(self.dt)

            # ------------------------------------------
            # Generate and send messages
            # ------------------------------------------
            if current_time + 1e-9 >= next_message_time:
                for sender in self.vehicles:
                    #Vehicle sends message over the network. There is a pos and vel uncertainty that can be changed
                    message = (
                        sender.generate_message(
                                timestamp=current_time,
                
                                pos_uncertainty=0.2, #TO BE CHANGED
                
                                vel_uncertainty=0.1 #TO BE CHANGED
                            )
                    )
                
                    #send message to other vehicles excluding itself
                    for receiver in self.vehicles:
                        if receiver.vehicle_id == sender.vehicle_id:
                                continue
                
                        if self.is_nearby(sender, receiver, self.communication_range):
                            self.network.send(message,current_time, receiver.vehicle_id)

                #update message time interval
                next_message_time += self.message_interval
            
            # ------------------------------------------
            # Get delivered messages from the network
            # ------------------------------------------
            delivered_messages = (
                self.network.delivered_messages(
                    current_time
                )
            )

            # ------------------------------------------
            # Process delivered messages
            # ------------------------------------------
            for receiver_id, message, delay in delivered_messages:

                receiver = (self.find_vehicle(receiver_id))

                if receiver is None:
                    continue

                
                # Store message in receiving vehicle
                receiver.receive_message(message)

                sender = (self.find_vehicle(message.object_id))
                
                if sender is None:
                    continue

                # ----------------------
                # Ground Truth
                # ----------------------
                truth = (sender.get_ground_truth())

                # ----------------------
                # Prediction
                # ----------------------
                pred_x, pred_y = (self.predictor.predict_pos(message,current_time))

                # ----------------------
                # Error / Validity
                # ----------------------
                # threshold can be changed
                result = (self.evaluator.evaluate(pred_x, pred_y, truth["x"], truth["y"], 0.5))

                movement_type = message.movement_model

                movement_metric = self.movement_metrics[movement_type]

                movement_metric.record_aoi_error(message.get_aoi(current_time),result["error"])

                # ----------------------
                # Print information
                # ----------------------
                """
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
            """

                # ----------------------
                # Run Algorithms and filter messages
                # ----------------------
                for algorithm in self.algorithms:

                    accepted = (

                        algorithm
                        .accept_message(
                            message,
                            current_time
                        )

                    )

                    metrics = self.metrics_collector[algorithm.name]
                    
                    metrics.record_aoi_error(message.get_aoi(current_time),result["error"])
                    
                    metrics.record_decision(actual_valid=result["valid"],accepted=accepted)

                    """
                    print(

                        f"{algorithm.name}: "
                        f"{accepted}"

                    )
                    """
                

            current_time += self.dt
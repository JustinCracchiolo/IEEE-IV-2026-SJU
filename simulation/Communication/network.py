import random

# ==========================Network Class=======================
"""
Network determines if a Message should be delivered over the network.
Message targets specific vehicles
It also keeps track of messages that have been delivered or those
stil in transit.
"""

"""
Contents:
    - constructor
    - send message
    - get delivered messages
    - network statistics
"""
# ===================================================================

class Network:

    # ==========================Network Consturctor=======================

    # Description: Set the parameters to min and max delay on 
    #              messages as well as packet loss 

    # Parameters:
    #  -  delay: communication dealy between messages is between 20-500 ms
    #  -  packet_loss: [0, 0.05, 0.1, 0.2]
    #  -  in_transit- an array that contains tuple of the arrival_time of 
    #                 a message and the message itself

    # Return:
    # - None
    # ==============================================================
    def __init__(self, delay_min=0.02, delay_max=0.5, packet_loss=0.05): 
        #NOTE: packet loss has to be a range of values [TO CHANGE]

        self.delay_min = delay_min
        self.delay_max = delay_max
        self.packet_loss = packet_loss

        #keeps track of message statistics for graphing and analysis
        self.messages_sent = 0
        self.messages_dropped = 0
        self.messages_delivered = 0
        
        self.in_transit = []

    # ==========================Send Message over Network=======================
    
        # Description: Determines whether to send a Message and who to send it to
        #              Based on packet loss and delay
    
        # Parameters:
        #  -  message: Message to reject or send over network
        #  -  current_time 
        #  -  receiver_id: vehicle to send message to
    
        # Return:
        # - None 
    # ============================================================================
    def send(self, message, current_time, receiver_id):

        # chance of packet_loss, do not send message
        if random.random() < self.packet_loss:
            self.messages_dropped += 1
            return

        #-------------------------------------------
        # No packet loss; send Message
        # simulating delay of message 
        delay = random.uniform(self.delay_min, self.delay_max)

        arrival_time = current_time + delay

        # add message to in_transit array
        self.in_transit.append((arrival_time, receiver_id, message, delay))

        self.messages_sent += 1

     # ==========================Check for Delivered Messages=======================
        
        # Description: Determines whether a message has been delivered or still in transit
        
        # Parameters:
        #  -  current_time 
        
        # Return:
        # - array of messages that have been delivered
    # ============================================================================
    def delivered_messages(self, current_time):
        
        delivered = []
        remaining = []
        
        for arrival_time, receiver_id, message, delay in self.in_transit:
            
            if arrival_time <= current_time:
                delivered.append((receiver_id, message, delay))
            else:
                remaining.append((arrival_time, receiver_id, message, delay))
            
        # update in_transit to only have messages that have not been delivered yet
        self.in_transit = remaining

        self.messages_delivered += len(delivered)
        
        return delivered

    # ==========================Get Network Statistics=======================
            
        # Description: Get count of all messages sent, dropped, and delivered
            
        # Parameters:
        #  -  None 
            
        # Return:
        # - object of results
    # ============================================================================
    def get_network_statistics(self):
        
        return {
            "messages_sent": self.messages_sent,
            
            "messages_dropped": self.messages_dropped,
            
            "messages_delivered": self.messages_delivered    
        }
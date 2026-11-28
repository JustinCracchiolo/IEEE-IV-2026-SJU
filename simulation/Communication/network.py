import random

#network class simulates delays transmitting messages between vehicles

class Network:

#--------------------------------------------------------
# constructor for Network 

# @params
    #  -  delay: communication dealy between messages is between 20-500 ms
    #  -  packet_loss: [0, 0.05, 0.1, 0.2]
    #  -  in_transit- an array that contains tuple of the arrival_time of a message and the message itself

    
    def __init__(self, delay_min=0.02, delay_max=0.5,
                 packet_loss=0.05): #note: packet loss has to be a range of values

        self.delay_min = delay_min
        self.delay_max = delay_max
        self.packet_loss = packet_loss

        self.in_transit = []

#--------------------------------------------------------
# sending a message over the network

# @params 

# - message: of type Message (/simulations/message.py)
# - current_time

    def send(self, message, current_time):

        # chance of packet_loss, do not send message
        if random.random() < self.packet_loss:
            return

        #simulating delay of message 
        delay = random.uniform(
            self.delay_min,
            self.delay_max
        )

        arrival_time = current_time + delay

        self.in_transit.append(
            (arrival_time, message)
        )

#--------------------------------------------------------
# returns a list of delivered messages at a given state. 
# Messages that have no been processed will remain in transit

# @params 

# - message: of type Message (/simulations/message.py)
# - current_time

# @return 
# - array of delivered messages
    def delivered_messages(self, current_time):
        
        delivered = []
        remaining = []
        
        for arrival_time, message in self.in_transit:
            
            if arrival_time <= current_time:
                delivered.append(message)
            else:
                remaining.append
                (
                    (arrival_time,message)
                )
            
        self.in_transit = remaining
        
        return delivered

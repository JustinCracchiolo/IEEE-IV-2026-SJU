from abc import ABC, abstractmethod

class ValidityAlgorithm(ABC):

    @abstractmethod
    def accept_message(self,message,current_time):
        pass

    
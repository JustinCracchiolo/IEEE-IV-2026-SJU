from abc import ABC, abstractmethod

class ValidityAlgorithm(ABC):

    @abstractmethod
    def accept(self,message,current_time):
        pass

    
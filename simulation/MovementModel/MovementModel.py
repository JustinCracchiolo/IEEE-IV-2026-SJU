from abc import ABC, abstractmethod

class MovementModel(ABC):

    @abstractmethod
    def update(self, vehicle, dt):
        pass
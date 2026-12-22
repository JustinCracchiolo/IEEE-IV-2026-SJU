from abc import ABC, abstractmethod
# ==========================Movement Model Class=======================
"""
Interface that has one abstract method.

All movement models need to update vehicle information
"""
# ===========================================================================
class MovementModel(ABC):

    @abstractmethod
    def update(self, vehicle, dt, nearby_vehicles = None):
        pass
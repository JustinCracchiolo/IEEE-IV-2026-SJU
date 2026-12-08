from abc import ABC, abstractmethod

# ==========================Validity Algorithm Class=======================
"""
Interface that has one abstract method.

All alogrithms need to decide how to accept a message.
"""
# ===========================================================================
class ValidityAlgorithm(ABC):

    @abstractmethod
    def accept_message(self,message,current_time):
        pass

    
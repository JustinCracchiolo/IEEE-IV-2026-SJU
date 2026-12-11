import math
# ==========================Validity Checker Class=======================

"""
Checks ground state value versus predicted values and finds the error and if it 
meets required thresholds
"""

"""
Contents:
    - calculate euclidian error 
    - check if valid 
    - evaluate for one threshold 
    - evaluate for multiple threholds
"""
# =========================================================================
class ValidityEvaluator:

    def __init__(self):
        pass

    #=========================Calculate error method===========================  
        # Description: compares the ground truth to predicted results 

        # Paramters:
        # - predicted_x: x position predicted by message data 
        # - predicted_y: y position predicted by message data 
        # - true_x: ground state for x position 
        # - true_y: ground state for y position
    
        # Returns:
        # - Euclidian error of position
    # =========================================================================== 

    def calculate_error(self, predicted_x, predicted_y, true_x, true_y):
        
        return math.sqrt(
            (predicted_x - true_x) ** 2
            +
            (predicted_y - true_y) ** 2
        )

    #=========================Check for Validity method===========================  
        # Description: see if the error meets threshold
    
        # Paramters:
        # - error: calculated position error
        # - threshold: number that error can not got over
        
        # Returns:
        # - True/False
    # =========================================================================== 

    def is_valid(self,error,threshold):
        return error <= threshold

    #=========================Find validity for a single threshold===========================  
        # Description: see if the error meets a single threshold
        
        # Paramters:
        # - predicted_x: x position predicted by message data 
        # - predicted_y: y position predicted by message data 
        # - true_x: ground state for x position 
        # - true_y: ground state for y position
        # - threshold: max possible error
            
        # Returns:
        # - True/False in object form
    # ========================================================================================

    def evaluate(self, predicted_x, predicted_y,true_x,true_y,threshold):

        error = self.calculate_error(
            predicted_x,
            predicted_y,
            true_x,
            true_y
        )

        return {
            "error": error,
            "valid": (
                error <= threshold
            )
        }

    #=========================Find validity for a multiple thresholds===========================  
        # Description: see if the error meets a single threshold
            
        # Paramters:
        # - predicted_x: x position predicted by message data 
        # - predicted_y: y position predicted by message data 
        # - true_x: ground state for x position 
        # - true_y: ground state for y position
                
        # Returns:
        # - True/False in object form
    # ========================================================================================

    def evaluate_all_thresholds(self, predicted_x, predicted_y, true_x, true_y):

        thresholds = [0.5, 1.0, 1.5, 2.0]

        error = self.calculate_error(predicted_x, predicted_y, true_x, true_y)

        results = {}

        for threshold in thresholds:

            results[threshold] = (
                error <= threshold
            )

        return {
            "error": error,
            "results": results
        }


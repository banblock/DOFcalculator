from model.calculate import DOFCalculator3D
import sys
import os
def calculate():

    input_path = sys.argv[1]
    if not isinstance(input_path, str) or not input_path:
        print("Error: Invalid input path")
        return False

    if not os.path.isfile(input_path):
        print("Error: Failed to load data : File not found")
        return False
    
    _, file_extension = os.path.splitext(input_path)
    valid_extensions = {'.urdf', '.xacro'}
    if file_extension.lower() not in valid_extensions:
        print("Error: Failed to load data : Incorrect file format")
        return False
        
    calculator = DOFCalculator3D()
    calculator.getURDF(input_path)
    result = calculator.calculate()
    print(result)

    return True

calculate()
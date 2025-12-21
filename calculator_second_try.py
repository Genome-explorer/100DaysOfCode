### Importing all the functions from calculator python module
import calculator_operator_functions
from calculator_operator_functions import addition

### Holder for values
calculation = 0

### Make a loop so the user will continue calculating as long as the user likes
continue_calculation = True
while continue_calculation:
    ### Ask user for first number
    first_number = int(input("What's the first number?: "))
    ### Display numerical operatiors
    operators = ["+", "-", "*","/"]
    ### Show each operator in new line
    for operator in operators:
        print(operator)
    ### Ask the user to pick an operator
    chosen_operator = input("Pick an operator: ")
    ### Ask the user for the second number
    second_number = int(input("What's the next number?: "))
    ### Nested loop for continued calculation
    using_output = True
    ### Perform chosen operation
    while using_output:
        if chosen_operator == "+":
            addition(first_number, second_number)
            first_number = calculation

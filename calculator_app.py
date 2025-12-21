## Calculator app

## 1 Create a While loop condition to continue calculations
more_calculations = True
while more_calculations:
    ## Takes first input number from user
    number_1st = int(input("What's the first number?: "))
    ## Display numerical operators
    operators = ["+", "-", "*","/"]
    ## Display each operator in a new line
    for x in operators:
        print(x)
    ## Ask user to pick an operator
    ######## Current value is a string
    chosen_operator = input("Pick an operator: ")
    ## Ask user to pick second number
    second_number = int(input("What's the next number?: "))
    ## Perform chosen operation
    if chosen_operator == "+":
        first_calculation = number_1st + second_number
    elif chosen_operator == "-":
        first_calculation = number_1st - second_number
    elif chosen_operator == "*":
        first_calculation = number_1st * second_number
    elif chosen_operator == "/":
        first_calculation = number_1st / second_number
    print(first_calculation)
    ### If user wants to continue replace and clear first calculation
    use_previous_cal = input(f"Type 'y' to continue calculationg with {first_calculation} "
                             f"or type 'n' to start a new calculation: ")
    continue_cal = True
    while continue_cal:
        if use_previous_cal == 'y':
            ## Change first number value to first calculation
            number_1st = first_calculation
            ######## Choose operation
            chosen_operator = input("Pick an operator: ")
            ## Ask user to pick second number
            second_number = int(input("What's the next number?: "))
            ######## Choose operation
            if chosen_operator == "+":
                first_calculation = number_1st + second_number
            elif chosen_operator == "-":
                first_calculation = number_1st - second_number
            elif chosen_operator == "*":
                first_calculation = number_1st * second_number
            elif chosen_operator == "/":
                first_calculation = number_1st / second_number
            print(first_calculation)
            use_previous_cal = input(f"Type 'y' to continue calculationg with {first_calculation} "
                                     f"or type 'n' to start a new calculation: ")
            if use_previous_cal == 'n':
                continue_cal = False

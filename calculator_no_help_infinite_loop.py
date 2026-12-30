### Drawing of calculator
print(fr"""_____________________
|  _________________  |
| |              /  | |
| |       /\    /   | |
| |  /\  /  \  /    | |
| | /  \/    \/     | |
| |/             JO | |
| |_________________| |
|  __ __ __ __ __ __  |
| |__|__|__|__|__|__| |
| |__|__|__|__|__|__| |
| |__|__|__|__|__|__| |
| |__|__|__|__|__|__| |
| |__|__|__|__|__|__| |
| |__|__|__|__|__|__| |
|  ___ ___ ___   ___  |
| | 7 | 8 | 9 | | + | |
| |___|___|___| |___| |
| | 4 | 5 | 6 | | - | |
| |___|___|___| |___| |
| | 1 | 2 | 3 | | x | |
| |___|___|___| |___| |
| | . | 0 | = | | / | |
| |___|___|___| |___| |
|_____________________|""")
### function that shows of all operations
def show_symbols():
    symbols = ["+","-","*", "/"]
    ## loop through list
    for symbol in symbols:
        print(f"{symbol}")
        print(f"\n")
### Calculation function
def calculation(number1,number2):
    ## Adding selected
    if operation == "+":
        combined_output = number_1 + number_2
        print(f"{number_1} + {number_2} = {combined_output}")
    elif operation == "-":
        combined_output = number_1 - number_2
        print(f"{number_1} - {number_2} = {combined_output}")
    elif operation == "*":
        combined_output = number_1 * number_2
        print(f"{number_1} * {number_2} = {combined_output}")
    elif operation == "/":
        combined_output = number_1 / number_2
        print(f"{number_1} / {number_2} = {combined_output}")
    return combined_output
## For option 'n'
continued_1 = True
## For option 'y'
continued_2 = True
while continued_2 == True:
    ## Ask user the first number
    number_1 = float(input("What's the first number?: "))
    show_symbols()
    ## Asking user which operation they want to select
    operation = input("Pick an operation: ")
    ## Ask user for the second number
    number_2 = float(input("What's the second number?: "))
    ## Perform the operation on the number
    combined_output = calculation(number_1,number_2)
    ## Asking user to continue or reset
    continue_or_rest = input(f"Type 'y' to continue calculating with {combined_output}, or type 'n' to start a new calculation: ").lower()
    if continue_or_rest == 'y':
        while continued_1 == True:
            number_1 = combined_output
            ## Asking user which operation they want to select
            operation = input("Pick an operation: ")
            ## Ask user for the second number
            number_2 = float(input("What's the second number?: "))
            ## Perform the operation on the number
            combined_output = calculation(number1=number_1, number2=number_2)
            continue_or_rest = input(f"Type 'y' to continue calculating with {combined_output}, or type 'n' to start a new calculation:  ").lower()
            if continue_or_rest == 'n':
                continued_1 = False
    if continue_or_rest == 'n':
        number_1 = 0
        number_2 = 0
        continued_1 = True


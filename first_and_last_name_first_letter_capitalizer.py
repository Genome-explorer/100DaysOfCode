### Task 1 for learning to build calculator
## Declare new function to captialize first letter in first name and last name
def format_name(f_name, l_name):
    first_name = ""
    last_name = ""
    ### Loops over every letter in first name
    for letter in f_name:
        ## Capitalizes first letter in first name
        if len(first_name) == 0:
            first_name = first_name + letter.upper()
        else:
            first_name = first_name + letter
    ### Loops over every letter last name
    for letter in l_name:
        ### Capitalize first letter in last name
        if len(last_name) == 0:
            last_name = last_name + letter.upper()
        else:
            last_name = last_name + letter
    ## Add space between first name and last name
    middle_space = " "
    ### Combine first name and last name
    full_name = first_name + middle_space + last_name
    ### Return the value of the full_name to where the function is called
    return full_name

## First name variable
fir_name = input("What is your first name user?: ").lower()
## Last name variable
las_name = input("What is your last name user?: ").lower()
## Assign positional arguments to the formate function, also call the format_name function
## Display results from format function
print(format_name(f_name = fir_name,l_name = las_name))

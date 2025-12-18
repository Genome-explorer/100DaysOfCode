# Create a function to find the max value in a list

## 1 Create list with values
age = [26,27,28,10,29,30,31]

ex_list = [21,78,100]
## 2 Define j_max function
def j_max(list):
    ## 3 Store max value
    max_value = 0
    ## 4 loop through all values in list
    for x in list:
        ## 5 conditional to store max value
        if x > max_value:
            max_value = x
        else:
            continue
    ## 6 Display max value
    print(max_value)
## 7 Test function
j_max(ex_list)

### Make a max function for a dictionary
## 1 Define the max dictionary function
def j_max_dic(dictionary):
    ## 2 Variable to store max value
    max_value = 0
    ## 3 Variable to store max key
    max_key = ""
    ## 4 Loop over each value in dictionary
    for key in dictionary:
        ## 5 Display value for the key
        if dictionary[key] > max_value:
            ## 6 Store max value
            max_value = dictionary[key]
            ## 7 Store key to max value
            max_key = key
        else:
            ## 8 Move on to the next key:value pair
            continue
    print(max_key)
    print(max_value)

## 8 test dictionary
ms_suits = {"Wing Zero":0, "Strike":105, "RX78":78}
j_max_dic(ms_suits)

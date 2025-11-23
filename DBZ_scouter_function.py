## 1 Counts to x amount of numbers
def count_to():
    ## 2 Ask user for amount to count to
    user_amount = int(input("What number do you want to count to? "))
    ## 3 For loop to display each number
    for number in range(0,user_amount):
        ## 4 Display number
        print(f"This number is {number + 1}")

## Finished count number function
count_to()

### Scouter function
## Defining Scouter function
def scouter():
    ## 1 Takes user input for power level
    power_level = int(input("What is the users power level? "))
    ## 2 Condition responese based on users power level
    ## 3 Low power level
    if power_level <= 1_000 and power_level == 0:
        ## 4 Laugh at power level
        print("Is this a joke? Ahahaha your power is disgrace to all living creatures. Even the roaches would be ashamed!")
    ## 5 low moderate power level
    elif power_level <= 5_000 and power_level > 1_000:
        ## 6 Display somewhat of challenge
        print("Not bad, I guess this can qualify as a workout.")
    ## 7 Moderate power level
    elif power_level <= 7_000 and power_level > 5_000:
        ## 8 Expressing a challenge
        print("Oh now this getting interesting! Let's make this a good fight. (^cracks knuckles) ")
    ## 9 High power level
    elif power_level <= 9_000 and power_level > 7_000:
        ## 10 Shocked at immense strenght
        print(".....Impossible! This cannot be! Ho-ho-How CAN YOU ANYONE EMIT THIS MUCH POWERRRRRR!!!!")
    # 11 Negative power level, so device is malfunctioning
    elif power_level < 0:
        ### 12 malfunctioning device
        print("What a negative power level? Nah, this device must be busted. I better recalibrate it.")

## Calling scouter function
scouter()




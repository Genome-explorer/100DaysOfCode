### Display treasure image
print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
## Display
print("Welcome to Treasure Island.")
## Display mission text
print("Your mission is to find the treasure.")
# Display crossroads text
print("You're at a cross road. Where do you want to go?")
# Display options
first_decision = input('\n       Type "left" or "right"\n')
### Output to first decision in the scenario
if first_decision == "left" or first_decision == "Left":
    ### Display where the user is current at, and next options
    second_decision = input("You\'ve come to a lake. There is an island in the middle of the lake.\n  Type \"wait\""" "
                            "to wait for a boat. Type \"swim\" to swim across.\n")
    ### Display Condition statement when user chose wait or swim
    if second_decision == "wait" or second_decision == "Wait":
        third_decision = input("You arrive at the island unharmed. There is a house with 3 doors.\n  One red, "
                               "one yellow and on blue. Which colour do you choose?\n")
        if third_decision == "red" or third_decision == "Red":
            ### Death 3
            print("It's a room full of fire. Game over.")
            ### Solution found treasure
        elif third_decision == "yellow" or third_decision == "Yellow":
            print("You found the treasure! You Win!")
            ### Death 4 last death
        elif third_decision == "blue" or third_decision == "Blue":
            print("You enter a room of beasts. Game over.")
    ### Death 2
    elif second_decision== "swim" or second_decision == "Swim":
        print("You get attacked by an angry trout. Game over.")
### Death 1
else:
    print("It's a room full of fire. Game over.")


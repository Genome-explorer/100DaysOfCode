#### Rock paper scissors
## 1 Display hand shake with computer oppenent
print(""""           d88b               __     __
           /78889            d7 7b  d7 7b
          d88889           d8`8b  d8`-8b _
         d888889         d8888b d8888b d7 7b
        d888888        d88888b d8888b d888b
       d8888884_____d888888b d888b  d888b
      d88888888888888888888,d888b  d888b _
     d888888888888888888888888b  d888b d7_b
   d8 88888888888888888888888,d8888b d888b
 d888 888888888888888888888888888b d8888b
   888 8888888888888888888888888b d888b
  88888888888888888888888888888,8888b
  8888888888 8888888888888888888888b
 888888888888 88888888888888888p8"
88888888888888`pj998ppppp88888"
8888888hjw888b
 88888888888b
""")
### Import random library
import random
#### I think I need to put the computers choices in a variable and then the put the variables in a list
list_of_hand_choices = [""""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)""","""" 
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)""", """"    
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
"""]
### Store computers choice image index number in variable
computer_choices_index_number = random.randint(0, len(list_of_hand_choices) - 1)
### Store computer choice image
index_computer_choice_image = list_of_hand_choices[computer_choices_index_number]
# ### Display choice image
# print(index_computer_choice_image)
# #### Display choice index number
# print(computer_choices_index_number)








### 2 Display Rock Paper Scissors Game
print("This is the ROCK, PAPER, SCISSORS TOURNAMENT")
### 3 Ask user if they wat to Shake Hands with the oppenent
shake = input("Ask user if they want to shake hands with the oppenent? (Yes or No) ")
### 4.1 If yes Display hand shaking
if shake == "Yes" or shake == "yes":
    print("""".                        __..,,... .,,,,,.
                     ''''        ,'        ` .
                               ,'  ,.  ..      `  .
                               `.,'      ..           `
                     __..,.             .  ..     .
                            ` .       .  `.  .` `
                                ,  `.  `.  `._|,..
                                  .  `.  `..'
                                   ` -'`''""")
else:
    ### 4.1 no shake option
    print("Let's get down to business!")
### 5 Ask user if they chose Rock, Paper, Scissors
response = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n"))
### 6.1 When users choses Rock Scenario
if response == 0:
    print(""""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)""")
    print("Computer chose:\n")
    print(index_computer_choice_image)


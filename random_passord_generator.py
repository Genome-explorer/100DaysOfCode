#### Random password generator
###### Easy version
# import random
# ## 1 Display password generator text
# print("Welcome to the PyPassword Generator!")
# ## 2 Ask and store the amount of letters from user
# letter_amount = int(input("How many letters would you like in your password? \n"))
# ## 3 Ask and store number amount of numbers from user
# number_amount = int(input("How many numbers would you like in your password? \n"))
# ## 3 Ask and store the amount of passwords in symbol amount
# symbol_amount = int(input("How many symbols would you like? \n"))
# ## 4 Display list of letters,symbols, and numbers
# letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
# numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
# symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
# ## 5 Create letter container
# letter_container = ""
# ## 6 Create numbers container
# number_container = ""
# ## 7 Symbols container
# symbol_container = ""
# ## 8 Loop over user specified amount of letters
# for letter in range(0, letter_amount):
#     ## Randomize selected letter
#     random_letter = random.choice(letters)
#     ## 9 Condition to stop loop at user specified letter_amount
#     if len(letter_container) == letter_amount:
#         break
#     else:
#         ## 10 Add the letter to the container
#         letter_container = letter_container + random_letter
# ## 11 Loop over user specified amount of numbers
# for number in range(0, number_amount):
#     ## Randomize selected letter
#     random_number = random.choice(numbers)
#     ## 12 Condition to stop loop at user specified number amount
#     if len(number_container) == number_amount:
#         break
#     else:
#         ## 13 Add the numbers to the container
#         number_container = number_container + random_number
# ## 14 Loop over user specified symbol amount
# for symbol in range(0,symbol_amount):
#     ## Randomize selected symbol
#     random_symbol = random.choice(symbols)
#     ## 15 Condition to stop loop at user specified symbol amount
#     if len(symbol_container) == symbol_amount:
#         break
#     else:
#         ## 16 Add the symbols to the container
#         symbol_container = symbol_container + random_symbol
# ## 17 Combine the strings
# combine_s = letter_container + number_container + symbol_container
# ## 18 Create Password from containers, in letter, number, and symbol order
# print("Your password is: " + letter_container + number_container + symbol_container)


######################
############## Random password generator
###### Hard version
import random
## 1 Display password generator text
print("Welcome to the PyPassword Generator!")
## 2 Ask and store the amount of letters from user
letter_amount = int(input("How many letters would you like in your password? \n"))
## 3 Ask and store number amount of numbers from user
number_amount = int(input("How many numbers would you like in your password? \n"))
## 3 Ask and store the amount of passwords in symbol amount
symbol_amount = int(input("How many symbols would you like? \n"))
## 4 Display list of letters,symbols, and numbers
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
## 5 Create letter container
letter_container = ""
## 6 Create numbers container
number_container = ""
## 7 Symbols container
symbol_container = ""
## 8 Loop over user specified amount of letters
for letter in range(0, letter_amount):
    ## Randomize selected letter
    random_letter = random.choice(letters)
    ## 9 Condition to stop loop at user specified letter_amount
    if len(letter_container) == letter_amount:
        break
    else:
        ## 10 Add the letter to the container
        letter_container = letter_container + random_letter
## 11 Loop over user specified amount of numbers
for number in range(0, number_amount):
    ## Randomize selected letter
    random_number = random.choice(numbers)
    ## 12 Condition to stop loop at user specified number amount
    if len(number_container) == number_amount:
        break
    else:
        ## 13 Add the numbers to the container
        number_container = number_container + random_number
## 14 Loop over user specified symbol amount
for symbol in range(0,symbol_amount):
    ## Randomize selected symbol
    random_symbol = random.choice(symbols)
    ## 15 Condition to stop loop at user specified symbol amount
    if len(symbol_container) == symbol_amount:
        break
    else:
        ## 16 Add the symbols to the container
        symbol_container = symbol_container + random_symbol
## 17 Combine the strings
combine_s = letter_container + number_container + symbol_container
## 18 Create Password from containers, in letter, number, and symbol order
print("Your password is: " + letter_container + number_container + symbol_container)
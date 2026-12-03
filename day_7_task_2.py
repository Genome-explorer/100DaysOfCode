### Demo Hangman game
## Importing random module
import random
## List of animals
word_list = ["aardvark", "baboon", "camel"]
## Selecting random animal from list
chosen_word = random.choice(word_list)
## Displaying random animal from list
print(chosen_word)
# TODO-1: Create a "placeholder" with the same number of blanks as the chosen_word
## Creating placeholder
placeholder = ""
## Adding _ to each position of letters in chosen word variable
for position in range(0,len(chosen_word)):
    placeholder = placeholder + "_"
## Display a hint for the word
print(f"{placeholder}")
# TODO-2: Create a "display" that puts the guess letter in the right positions and _ in the rest of the string.
display = ""
guess = input("Guess the letter: ").lower()
for x in range(0,len(chosen_word)):
    if chosen_word[x] != guess:
        display = display + "_"
    if chosen_word[x] == guess:
        display = display + guess
print(f"{display}")
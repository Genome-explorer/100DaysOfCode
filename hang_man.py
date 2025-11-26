### Creating hang man
## 1 Import random module
import random
### 2 Regular expression module to find letter position in string
import re

from thonny_for_loop_test import guessed_word

list_of_works =["hello", "bye"]
### 2 Randomly choose a word from the list
guessed_word = (random.choice(list_of_works))
### 4 Length of letter on text
length_of_guessed_word = len(guessed_word)
### 5 Space container
space_container = ""
### 5 Count Get spaces to ad
for x in range(0,length_of_guessed_word):
    space_container = space_container + "_"
#print(space_container)

### 3 Display hangman text
### 4 Display word to guess text
print("Word to guess: " + space_container)
### 4 Ask user for letter input
letter_guess = input("Guess a letter: ")
### 5 When guessed right conditional statement
for x in range (0,length_of_guessed_word):
    if letter_guess in guessed_word:
        print("Correct.")
        ### Find letter postion
        position = guessed_word.find(letter_guess)
        ### Since strings are immutable change to list
        space_container = list(space_container)
        ### Put the letter position in guess
        space_container[position] = letter_guess
        ###  Convert back to string
        space_container =''.join(space_container)
        print(space_container)
        continue
else:
    print("You guessed a, that's not in the word. You lose a life.")
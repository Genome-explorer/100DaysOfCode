import random
word_list = ["aardvark", "baboon", "camel"]

chosen_word = random.choice(word_list)
print(chosen_word)

# TODO-1: Create a "placeholder" with the same number of blanks as the chosen_word

guess = input("Guess a letter: ").lower()
## 1 Create placeholder for guessed word
placeholder = ""
## 2 Add the amount of letter space for the guessed word
for x in range(0,len(chosen_word)):
    placeholder = placeholder + "_"
print(placeholder)
## 3 Asking user to guess a letter
guess = input("Guess a letter: ").lower()
# TODO-2: Create a "display" that puts the guess letter in the right positions and _ in the rest of the string.
## 4 Represents the index position of the correct chosen letter each time in the loop
loop_cycle = 0
for letter in chosen_word:
    if letter == guess:
        ## Count the instances of the letter shown
        guess_number_instances = chosen_word.count(guess)
        ## Find position in the letter
        position = loop_cycle
        ## Since strings are immutable change chosen word to list
        placeholder = list(placeholder)
        ## Put letter position in guess
        placeholder[position] = letter
        ## Convert back to string
        placeholder = ''.join(placeholder)
        loop_cycle += 1
    ### letter seen more than once case
    else:
        loop_cycle += 1
print(placeholder)


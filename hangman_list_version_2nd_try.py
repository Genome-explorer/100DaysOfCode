### imported packages
import random
### Display appbrewery.com
print("www.appbrewery.com")
### Display hangman banner in ascii style
print(r""""$$   $$
  $$ |  $$ |
  $$ |  $$ | $$$$$$r\  $$$$$$$\   $$$$$$\  $$$$$$\$$$$\   $$$$$$\  $$$$$$$\
  $$$$$$$$ | \____$$\ $$  __$$\ $$  __$$\ $$  _$$  _$$\  \____$$\ $$  __$$\
  $$  __$$ | $$$$$$$ |$$ |  $$ |$$ /  $$ |$$ / $$ / $$ | $$$$$$$ |$$ |  $$ |
  $$ |  $$ |$$  __$$ |$$ |  $$ |$$ |  $$ |$$ | $$ | $$ |$$  __$$ |$$ |  $$ |
  $$ |  $$ |\$$$$$$$ |$$ |  $$ |\$$$$$$$ |$$ | $$ | $$ |\$$$$$$$ |$$ |  $$ |
  \__|  \__| \_______|\__|  \__| \____$$ |\__| \__| \__| \_______|\__|  \__|
                                $$\   $$ |
                                \$$$$$$  |
                                 \______/""""")
### Hangman body list
hangman = ['''
  +---+
  |   |
      |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', r'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''', r'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''', r'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''']
word_bank = ["aardvark", "baboon", "camel"]
### Display word to guess
chosen_word = random.choice(word_bank)
### Underscores representing the chosen word letter amount
chosen_word_U = ""
for letters in range(0,len(chosen_word)):
    if letters < len(chosen_word):
        chosen_word_U = chosen_word_U + "_"
print(f"{chosen_word_U}")


chosen_word_l = list(chosen_word_U)
#print(chosen_word_l)
## Start counter
start_counter = 0
## Counter
## Lives left
lives_left = 6
## Total lives
total_lives = 6
### Using a list to put guessed letters while loop
while "_" in chosen_word_l and lives_left != 0:
    print(f"****************************{lives_left}{"/"}{total_lives}"" LIVES LEFT""{""****************************""}""")
    ### Asking user to guess a letter
    letter = input("Guess a letter: ").lower()
    ## Replace underscore with letter
    if letter in list(chosen_word):
        for x in range (0, len(chosen_word)):
                if chosen_word[x] == letter:
                    chosen_word_l[x] = chosen_word[x]
        print("".join(chosen_word_l))
    if letter not in chosen_word:
        start_counter = start_counter + 1
        lives_left = lives_left - 1
        print(f"You guessed {letter} that's not in the word. You lose a life.")
    print(f"{hangman[start_counter]}")
    if lives_left == 0:
        print(f"$$$$$$$$$$$$$$$$$$$$$$The Mystery Word Was {chosen_word}!. You Have Lost$$$$$$$$$$$$$$$$$$$$$$")
    if "_" not in chosen_word_l:
        print(f"{chosen_word}. You Are Victorious!")
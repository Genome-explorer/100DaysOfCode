### Importing random module (contains random number generator)
import random

#### Coin flip Generator
### 1 Store random number in variable for coin flip decision
flip = random.randint(0,1)
### 2 Create conditional for Heads and Tails
if flip == 0:
    print("Heads")
else:
    print("Tails")


#### How to call your own module
### Importing random module
import random
### Importing the module I created
# import johnthan_module

# ### Selects a random number between 0 and 5
# random_num = random.randint(0, 5)
# print(random_num)
# print(johnthan_module.fav_num)
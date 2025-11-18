###### Random activity Generator

### 1 Import random module, that has functions that random select numbers or floats
import random

## 2 List of activities (4 fun activities, 2 less fun activities
activities = ["Video games.", "Read articles.","Watch TV (Show).","Read a book.","Clean the Room.","Clean Shower."]
## ## 3 Using random number generated to select placement value in list
## By using random choice function takes a list as input and randomly selects any element in the list
print(random.choice(activities))
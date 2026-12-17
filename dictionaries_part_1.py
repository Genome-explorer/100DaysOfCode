### Practice using  dictionaries
### Creating dictionary
friends_anime = {"zion":"Gundam",
                 "oscar":"air gear",
                 "jadan":"bleach",
}
## Displaying the value for zion key
print(friends_anime["zion"])

## Empty dictionary
personal_life = {}
## Adding a key and value to a dictionary
personal_life["fun"] = "video_games"
print(personal_life["fun"])
print(f"{personal_life}")
### Editing an existing value in a dictionary
friends_anime["oscar"] = "naruto"
print(f"{friends_anime["oscar"]}")

### Looping through a dictionary and displaying all the keys
for keys in friends_anime:
    print(f"{keys}")

### Looping through a dictionary and displaying all the values
for keys in friends_anime:
    print(f"{friends_anime[keys]}")
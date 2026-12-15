## Developing love calculator based how many letters from both users matches love and true
def calculate_love_score(name_1, name_2):
    name_1 = name_1.lower()
    name_2 = name_2.lower()
    name_3 = name_1 + name_2
    name_1_love_score = 0
    name_2_love_score = 0
    for x in name_3:
        if x in "love":
            name_1_love_score = name_1_love_score + 1
    for x in name_3:
        if x in "true":
            name_2_love_score = name_2_love_score + 1
    print(f"The love score is: {name_2_love_score}{name_1_love_score}")

calculate_love_score(name_1 = f"Kanye West", name_2 = f"Kim Kardashian")
### Deal with repeating letters in love calculator..........
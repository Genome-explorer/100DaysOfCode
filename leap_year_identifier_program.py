### Leap year function
## Declare leap year function
def leap_year(years):
    ### Determine if year is divisible by 4
    if years % 4 == 0 and years % 100:
        if years % 400 == 0:
            return True
        else:
            return False
    elif years % 4 == 0 and years % 100 == 0:
        return False
    elif years % 4 == 0:
        return True
    else:
        return False

## Calling function
year_num = int(input("What year do you want to input user?: "))
print(leap_year(year_num))


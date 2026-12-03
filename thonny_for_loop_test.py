def is_leap_year(year):
    # Write your code here. 
    # Don't change the function name.
    ## 1 is a leap year
    x = 0 
    y = 0 
    z = 0
    if year % 4 == 0 and year % 100 != 0:
        leap1 = True
        x = 1
    if year % 100 and year % 400 == 0:
        y = 1
    if year % 4 == 0 and year % 100 == 0 and year % 400 == 0:
        z = 1
    if x == 1:
        return True
    if y == 1:
        return True
    if z == 1:
        return True
    else:
        return False
year = 2000
print(is_leap_year(year))
https://github.com/Genome-explorer/100DaysOfCode/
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

git remote set-url origin https://Genome-explorer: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@github.com/Genome-explorer/100DaysOfCode.git
### 1 Displays a greetinng about tip
print("Welcome to the tip calculator!")
### 2 Ask the user the cost of bill and store the value in cost variable
cost = float(input("What was the total bill?" + " $"))
### 3 Ask user the percentage of the tip and store value in tip_percent
tip_percent_before_conversion = float(input("How much tip wwould you like to give? 10, 12 or 15? "))
### 4 Convert user whole number to decimal fraction for tip percent
tip_percent_after_conversion = tip_percent_before_conversion * 0.01
### 4 Ask user how many people will split the bill, store value in person_split
person_split = int(input("How many people to split the bill? "))
### 5 Calculate how much each person should pay for the bill
dollar_amount_per_person = round(((cost + (cost * tip_percent_after_conversion))/person_split),2)
### 6 Display string statement and the amount each person should pay to cover the bill
print(f"Each person should pay: $ {dollar_amount_per_person}")
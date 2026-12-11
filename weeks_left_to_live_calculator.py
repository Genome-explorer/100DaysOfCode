#### Calculating how many weeks the user has left to live until age 90

## Weeks left till age 90 function
def life_in_weeks(user_age):
    ## Convert user age from years to weeks
    users_age_in_weeks = user_age * 52
    ## Convert 90 years to weeks
    weeks_age_90 = 90 * 52
    ## Find the amount of weeks the users has left until age 90
    weeks_left_till_90 = weeks_age_90 - users_age_in_weeks
    print(f"You have {weeks_left_till_90} weeks left.")

life_in_weeks(30)
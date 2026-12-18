### Nested Dictionary
travel_log = {
    "France": ["Paris", "Lille",
    "Dijon"],
    "Germany": ["Stuttgart",
    "Berlin"]
}
print(travel_log["France"][1])

### Calling out D from a nested list
nested_list = ["A","B",["C","D"]]
print(f"{nested_list[2][1]}")

###  Displaying Stuttgart from nested dictionary
travel_log = {
    "France": {
        "cities_visited":["Paris",
        "Lille","Dijon"],
            "total_visits": 12
        },
        "Germany": {
            "cities_visited": ["Berlin",
            "Hamburg", "Stuttgart"],
            "total_visits": 5
    },
}
### Displaying stuttgart
print(f"{travel_log["Germany"]["cities_visited"][2]}")


order = {
    "starter": {1: "Salad", 2: "Soup"},
    "main": {1: ["Burger", "Fries"], 2: ["Steak"]},
    "dessert": {1: ["Ice Cream"], 2: []}
}
print(f"{order["main"][2][0]}")
### Silent Bidder program
## Import module to clear python console

## Display judge stick
logo = r'''
                         ___________
                         \         /
                          )_______(
                          |"""""""|_.-._,.---------.,_.-._
                          |       | | |               | | ''-.
                          |       |_| |_             _| |_..-'
                          |_______| '-' `'---------'` '-'
                          )"""""""(
                         /_________\\
                       .-------------.
                      /_______________\\
'''
print(logo)
## Empty dictionary to store bidder names and bider dollar amount
name_bid = {}
### Welcome the user to the online auction
print(f"Welcome to the secret auction program.")
## To make the program continue running if theres more people bidding
more_bids = True
while more_bids == True:
    name = input("What is your name?: ")
    bid_amount = int(input(f"What's your bid?: $"))
    name_bid[name] = bid_amount
    other_bidders = input(f"Are there any other bidders? Type 'yes' or 'no' .").lower()

    if other_bidders == 'yes':
        ## Clear the screen for the new bidder
        print("\n" * 30)
        more_bids == True
    if other_bidders == 'no':
        ## Find the bidder with highest amount (max)
        highest_bidder = max(name_bid,key=name_bid.get)
        ### Store the highest bid amount in variable
        highest_bid_amount = name_bid[highest_bidder]
        print(f"The winner is {highest_bidder} with a bid of ${highest_bid_amount}.")
        more_bids = False

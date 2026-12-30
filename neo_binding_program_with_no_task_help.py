### Ascii art of ganvile
print(f"{r"""""               .__
              /~=\X~=\,
              Y)=_,~\=J7\,
              .+  `~=\_`~D
            .W'       :*+!
            @ ~\=_,   |,
           |!     `~=\_K
           @           P
          :!          |'
          Z           #W~\=_,
          5\=_,      |#P    `~=\_
          \,  `~=\_  @ ~\=_,     ~\=_,
        ._/!       ~8!     `~=\_     `~=\_
        | ~\=_,   //'           ~\=_,     ~\=_, _
        YG=\_ `~=\W,                `~=\_     `V ~\=_,
         `~=_~~==_,P                     ~\=_, |     `~=\_
             ~~\==/'                         `V_          ~\=,
  |XXXXXXXXXXXXXXXXXXXX8                        ~\=_,       |W
 P~~~~~~~~~~~~~~~~~~~~~~~V                          `~\=_, .*W
 ~V********************M~~                               `~+~M
r=+*********************==q
|                         |
K~T~T~T~T~T~T~T~T~T~T~T~T~T
------------------------------------------------
"""}")
### Displaying starting text for program
print(f"Welcome to the secret auction program.")
### keys and values
bids = {}
more_bids = True
while more_bids == True:
    ## Input user name
    name_1 = input("What is your name?: ")
    ## Input user bit
    bid_1 = int(input("What's your bid?: $"))
    bids[name_1] = bid_1
    ## Ask if there's more bidders
    more_biders = input("Are there any other bidders? Type 'yes' or 'no'. \n").lower()
    if more_biders == "yes":
        for space in range(0,25):
            print(f"\n")
    else:
        ### List of values in the list
        values = []
        ## Name of the winning bidder
        winner_name = ""
        ## Index to compare values in the values list
        timer = 0
        ## Loop over each value in dictionary
        for key in bids:
            ## Add value to list
            values.append(bids[key])
            if timer > 0:
                if bids[key] > values[timer - 1]:
                    winner_name = key
            timer = timer + 1
        ## Stores max value = winning bid
        winning_bid = max(values)
        ## Display winning bidder and winning bid
        print(f"The winner is {winner_name} with a bid of ${winning_bid}.")
        ### End bidding
        more_bids = False
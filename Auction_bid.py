from Art import logo 
from greatest_bidder import greatest
print(logo)
print("Welcome to the secret auction program.")
auction_bids={}
next_bid=True
while next_bid:
  name=str(input("What is your name?:"))
  bid=int(input("What's your bid?:"))
  auction_bids[name]=bid
  next_bidder=str(input("Are there any other bidders? Type 'yes' or 'no'."))
  print("\n"*100)
  if(next_bidder=="yes"):
    next_bid=True
  else:
    next_bid=False
greatest(auction_bids)
def greatest(auction_bids):
  greatest_bid=0
  greatest_bidder=""
  for i in auction_bids:
    if(auction_bids[i]>greatest_bid):
      greatest_bid=auction_bids[i]
      greatest_bidder=i
  print(f"The winner is {greatest_bidder} with a bid of {greatest_bid}")
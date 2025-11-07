listprice = float(input("Enter the selling price of the product"))
cost= float(input("Enter the actual cost of the product"))
if listprice>cost:
    Profit = listprice-cost
    print("your profit is", Profit)
elif listprice==cost:
    print("No profit or loss")
else:
    Loss = cost-listprice
    print("Total amount lost is ", Loss)
# I added a transaction summary at the end I also a compliment
# I added 3% festival discount for the customers

# I prompted the user
child_meal= float(input("The price of a child's meal is? $"))
adult_meal= float(input("the price of an adult's meal is? $"))
nchildren= int(input("How many children are there? "))
nadult= int(input("How many adults are there? "))
print()

# the total
Subtotal= round(child_meal*nchildren + adult_meal*nadult, 2)
print(f"Subtotal: ${Subtotal}")
print()

# Getting the rate
rate= float(input("What is the sales tax rate? (in %) "))
Tax_rate= round(Subtotal*rate/100, 2)
print(f"Sales Tax: ${Tax_rate}")
festival_discount= 0.3
print("Festival discount is 3%")
total= round(Tax_rate+Subtotal, 2)
Total= round(total-total*0.3, 2)

print(f"Total: ${Total}")
print()



p_amount=float(input("What is the payment amount? "))
change= round(p_amount-Total, 2)
print(f"Change: ${change}")
print()
print("-------------------------------------------")
print("Transaction Summary")
print(f"Subtotal: ${Subtotal}")
print(f"Sales Tax: ${Tax_rate}")
print("Festival discount 3%")
print(f"Total: ${Total}")
print(f"paid: ${p_amount}")
print(f"Change: ${change}")
print("-------------------------------------------")
print("Thank you for your patronage! do have a wonderful day")
print()



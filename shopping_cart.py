actions =["Add item", "View ", "Remove item", "Compute total", "Quit"]
item_list = []
item_price = []
comp_list = []
x_item = ""

print("Welcome to the Shopping Cart Program!")

while  x_item != 5:
     print("\nPlease enter the items for your shopping cart (type: 5 (quit) to finish):")
     for i in range (len(actions)):
         print(f"{i+1}. {actions[i]}")
     x_item = int(input("Please enter an action number: "))
     while x_item < 1 or x_item > 5:
         print("Sorry, that is not a valid action number. Please try again.")
         x_item = int(input("Please enter an action number: "))
     if x_item == 1:
            x_item = input("What item would you like to add? ").lower()
            x_price = float(input(f"What is the price of {x_item}? $"))
            print(f"{x_item.title()} has been added to the cart at a price of ${x_price:.2f}\n")
            item_list.append(x_item.title())
            item_price.append(x_price)
            comp_list.append(f"{x_item.title()} - ${x_price:.2f}")
     elif x_item == 2:
            print("\nThe contents of the shopping cart are:")
            for item in range(len(comp_list)) :
                print(f"{item+1}. {comp_list[item]}")
     elif x_item == 3:
          print("The contents of the shopping cart are:")
          for item in range(len(comp_list)):
              print(f"{item+1}. {comp_list[item]}")    
          item_remove = int(input("\nEnter the digit of the item you would want to remove?")) 
          while item_remove > len(comp_list) or item_remove == 0:
                print("Sorry, that is not a valid item number.. Please try again.")
                item_remove = int(input("\nEnter the digit of the item you would want to remove?"))
          removed_item = comp_list.pop(item_remove - 1)
          removed_item = item_list.pop(item_remove - 1)
          removed_price = item_price.pop(item_remove - 1)
          print("Item removed.")
     elif x_item == 4:
          print(f"The total price of the items in the shopping cart is ${sum(item_price):.2f}")  
     else:
            
            print("Thank you. Goodbye!")

          
        
items = []
new_items = ""
print("Please enter the items of the shopping list (type: quit to finish):")
while new_items.lower() != "quit":
  new_items = input("Item: ")
  if new_items.lower() != "quit":
    new_items = new_items.title()
    items.append(new_items)

print("\nYour Shopping List:")
for item in items:
  print(item)    

print("\nThe shopping list with indexes is:")
for i in range(len(items)):
  print(f"{i + 1}. {items[i]}")  
#for index, intem in enumerate(items, start=1):
  #print(f"{index}. {item}")

insert_item= input("\nEnter an item to insert at the beginning of the list: ")
items.insert(0, insert_item.title())
    
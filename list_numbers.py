lists = []
x_list = ""
print("Enter a list of numbers, type 0 when finished.")
while x_list != "0":
    x_list = input("Enter number: ")
    if x_list != "0":
        lists.append(int(x_list))

sum_numbers = sum(lists)
average = sum_numbers / len(lists) if lists else 0
largest_number = max(lists) if lists else None
smallest_number = min(lists) if lists else None
smallest_positive =
print("The sum is:", sum_numbers)
print("The average is:", average)
print("The largest number is:", largest_number)
print

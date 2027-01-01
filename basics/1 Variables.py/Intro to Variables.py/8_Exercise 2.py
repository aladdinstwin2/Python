# Exercise 2: Write shopping cart program that allows the user to input the item, price of an item and the quantity of that item. The program should then calculate the total cost for that item and display it to the user.

Item = input("What item would you like to purchase?: ")
price = float(input(f"What is the price of {Item}?: "))
quantity = int(input(f"How many {Item} would you like to purchase?: "))
total  = price * quantity
print(f"The total cost for {quantity} X {Item}/s is: ${total}")


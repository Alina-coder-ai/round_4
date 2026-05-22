
item = input("Enter your item name: ")
price = float(input("Enter the price of the item: "))
quantity = int(input("Enter the quantity of the item: "))
for i in range(quantity):
    print(f"{i}. {item} - ${price:.2f}")
total_cost = price * quantity
if total_cost > 1000:
    print("You got a 10% discount! Your total cost is: ${:.2f}".format(total_cost * 0.9))
else:
    print("Your total cost is: ${:.2f}".format(total_cost))
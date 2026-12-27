item = input("Hi, welcome to Python e-Commerce! What would you like to sell? ")         # saves the value of item
price = int(input("How much do you want to sell it? "))                                 # holds price value
qty = int(input("How many quantities do you want to sell? "))                           # quantity value
discount = int(input("For the discount? "))                                             # * by discount
total = price * qty


print(f"Your total before {discount}% discount is: {total}.")
print(f"{total * discount / 100} is the discount in yen.")
print(f"And with it, it becomes {total * (100 - discount) / 100} for your {item}.")
child_price = float(input("what is the prizce of a childs meal?"))
children = int(input("how many children are there?"))

adult_price = float(input("what is the price of an adults meal?"))
adults = int(input("how many adults are there"))

subtotal = (child_price * children) + (adult_price * adults)
print(f"subtotal: ${subtotal:.2f}")

sales_tax_rate = float(input("what is the sales tax rate?"))
sales_tax = subtotal * (sales_tax_rate / 100)
print(f"sales tax: ${sales_tax:.2f}")
total = subtotal + sales_tax
print(f"total: ${total:.2f}")

tip_rate = float(input("What tip percentage would you like to give? "))
tip = total * (tip_rate / 100)
final_total = total + tip

payment = float(input("what is the payment amount?"))

change = payment - final_total

print(f"change: ${change:.2f}")

print(f"Tip: ${tip:.2f}")
print(f"Final Total: ${final_total:.2f}")











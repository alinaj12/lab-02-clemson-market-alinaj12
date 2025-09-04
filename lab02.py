print("Welcome to the Clemson Market!")

print("We have the following items available:\n")
print("Bag of Chips: $5.99 each")
print("Turkey Sandwich: $13.23 each")
print("Bananas: $2.73 per lb")


#Gather user input for number of chips and sandwiches (integers)
print("How many bags of chips do you want?")
num_chips = int(input())

print("How many turkey sandwiches do you want?")
num_sandwiches = int(input())

#Gather user input for lbs of bananas (float)
print("How many lbs of bananas do you want?")
lbs_bananas = float(input())


# Calculate price for total chips, total sandwiches, total bananas
total_chips = num_chips * 5.99
total_sandwiches = num_sandwiches * 13.23
total_bananas = lbs_bananas * 2.73

# Calculate total before tax and output
subtotal_cost = total_chips + total_sandwiches + total_bananas


# output total before tax in dollars
print(f"Your total before tax is ${subtotal_cost:.2f}.")


#get tax rate from user input, convert percent to decimal
print("Please enter the tax rate:")
tax_rate = float(input())

#calculate total after tax
total_cost = subtotal_cost + subtotal_cost * (tax_rate/100)


# output total after tax in dollars
print(f"Your total after tax is ${total_cost:.2f}. Thank you for shopping at the Clemson Market!")
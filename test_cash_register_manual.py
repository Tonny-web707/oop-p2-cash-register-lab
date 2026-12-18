
from lib.cash_register import CashRegister

# Create a cash register with a 20% discount
register = CashRegister(20)

# Add products
register.add_item("Shoes", 2000, 2)
register.add_item("Shirt", 1000, 1)

# Display purchase information
print("Original total:", register.total)
print("Items purchased:", register.items)

# Apply discount
register.apply_discount()
print("Discounted total:", register.total)

# Void the last transaction
register.void_last_transaction()

print("Total after void:", register.total)
print("Remaining items:", register.items)

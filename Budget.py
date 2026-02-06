# Professional Budget Tracker 2.0
print("--- Chennai Finance Tracker ---")

income = float(input("Enter your total monthly income: "))
expenses_data = [] # List to store dictionaries like {'name': 'Milk', 'price': 40}
total_spent = 0
running = True

while running:
    print(f"\nTotal Spent so far: {total_spent}")
    print("1. Add an expense")
    print("2. Finish and see summary")
    
    choice = input("Select an option (1 or 2): ")

    if choice == '1':
        item_name = input("What did you buy? ")
        item_price = float(input(f"How much did {item_name} cost? "))
        
        # We store the name and price together as a 'dictionary'
        expense_entry = {"name": item_name, "price": item_price}
        expenses_data.append(expense_entry)
        
        total_spent += item_price # Short way to write total_spent = total_spent + item_price
        print(f"Recorded: {item_name} for {item_price}")
    
    elif choice == '2':
        running = False

# --- FINAL SUMMARY ---
print("\n" + "="*30)
print("      FINAL REPORT")
print("="*30)

print(f"Total Income:   {income}")
print(f"Total Expenses: {total_spent}")
print(f"Net Savings:    {income - total_spent}")
print("-" * 30)

print("Items Purchased:")
# This 'for' loop goes through our list and pulls out the keys
for entry in expenses_data:
    print(f"- {entry['name']}: {entry['price']}")

print("="*30)
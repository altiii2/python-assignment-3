
customer_name = input("Enter customer name: ")
subtotal = 0.0
items_count = 0

while True:
    item = input("Enter item name (or 'done' to finish): ")
    if item.lower() == "done":
        break

    price = float(input("Enter price: "))
    subtotal += price
    items_count += 1

print(f"\nCustomer: {customer_name.upper()}")
print(f"Items: {items_count}")
print(f"Subtotal {subtotal} KZT")

# Task D2 - Time-Based Discount (if/elif/else)
hour = int(input("\nEnter current hour (0-23): "))
discount_percent = 0
time_label = ""

if 6 <= hour < 12:
    time_label = "Morning discount"
    discount_percent = 10
elif 12 <= hour < 17:
    time_label = "No discount"
    discount_percent = 0
elif 17 <= hour < 22:
    time_label = "Evening discount"
    discount_percent = 5
else:
    print("Closed")
    exit()

discount_amount = subtotal * (discount_percent / 100)
total_after_discount = subtotal - discount_amount
tip = total_after_discount * 0.10
final_total = total_after_discount + tip

print(f"Time period: {time_label}")
print(f"Discount: {discount_amount} KZT")
print(f"Tip (10%): {tip} KZT")
print(f"Total: {final_total} KZT")

# Task D3 - Name Analysis (strings)
print(f"\nName uppercase: {customer_name.upper()}")
print(f"Name lowercase: {customer_name.lower()}")
print(f"Name length: {len(customer_name)}")

if customer_name[0].upper() == 'A' or customer_name[0].upper() == 'S':
    print("VIP customer")
else:
    print("Regular customer")
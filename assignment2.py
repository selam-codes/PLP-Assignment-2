def calculate_discount(price, discount_percent):
    if discount_percent >= 0.2:
        print("Applying discount...")
        discount_amount = price * discount_percent
        final_price = price - discount_amount
        return final_price
    else:
        print("Discount too low, no discount applied.")
        return price
    
entry_price = float(input("Enter the price of the item: "))
entry_discount = float(input("Enter the discount percentage (as a decimal): "))
final_price = calculate_discount(entry_price, entry_discount)
print(f"The final price is: {final_price}")
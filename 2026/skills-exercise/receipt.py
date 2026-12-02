def print_receipt(item, price, area):
    print("=== RECEIPT ===")
    print(f"Item: {item}")
    print(f"Total: ${price:.2f}")
    print(f"Area: {area}\n")


print_receipt("Mango Smoothie", 5.00, "Upper Town")
print_receipt("Blue Bead Bracelet", 15.00, "Golden Rock")

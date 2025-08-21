#Auto-Generated Invoice Generator

import os
from datetime import datetime

INVOICE_DIR = "invoices"
os.makedirs(INVOICE_DIR, exist_ok=True)

def generate_invoice(invoice_id, customer_name, items):
    """
    items: list of tuples [(item_name, quantity, price_per_unit), ...]
    """
    filename = os.path.join(INVOICE_DIR, f"invoice_{invoice_id}.txt")
    total_amount = 0
    
    with open(filename, "w", encoding="utf-8") as file:
        file.write("==== Auto-Generated Invoice ====\n")
        file.write(f"Invoice ID: {invoice_id}\n")
        file.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        file.write(f"Customer: {customer_name}\n\n")
        file.write(f"{'Item':20} {'Qty':>5} {'Price':>10} {'Total':>10}\n")
        file.write("-" * 50 + "\n")
        
        for item_name, qty, price in items:
            total = qty * price
            total_amount += total
            file.write(f"{item_name:20} {qty:>5} {price:>10.2f} {total:>10.2f}\n")
        
        file.write("-" * 50 + "\n")
        file.write(f"{'Grand Total':35} {total_amount:>10.2f}\n")
        file.write("=" * 50 + "\n")
    
    print(f"✅ Invoice saved as {filename}")

# Example usage
if __name__ == "__main__":
    invoice_id = input("Enter invoice ID: ")
    customer_name = input("Enter customer name: ")
    items = []
    
    while True:
        item_name = input("Enter item name (or 'done' to finish): ")
        if item_name.lower() == "done":
            break
        try:
            qty = int(input("Enter quantity: "))
            price = float(input("Enter price per unit: "))
            items.append((item_name, qty, price))
        except ValueError:
            print("❌ Invalid input. Try again.")
    
    generate_invoice(invoice_id, customer_name, items)

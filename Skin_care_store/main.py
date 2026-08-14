from datetime import datetime
# --------------------------- Welcome Message ---------------------------
print("=" * 60)
print(f"{'Welcome to the Product Management System':^60}")
print(f"{'Buy and Sell Products Easily with Invoicing':^60}")
print("=" * 60)
# --------------------------- Helper Functions ---------------------------

def read_products(filename):
    d = {}
    try:
        file = open(filename, 'r')
        data = file.readlines()
        file.close()
        item_id = 1
        for line in data:
            line = line.strip().split(",")
            if len(line) == 5:
                d[item_id] = line
                item_id += 1
    except FileNotFoundError:
        print("Error: File not found.")
    return d

def save_products(filename, d):
    file = open(filename, "w")
    for product in d.values():
        file.write(",".join(product) + "\n")
    file.close()
    
def display_products(d):
    print("\n" + "-" * 90)
    print(f"{'ID':<4}{'Product Name':<20}{'Company':<20}{'Qty':<8}{'Price':<10}{'Country':<15}")
    print("-" * 90)
    for pid, details in d.items():
        print(f"{pid:<4}{details[0]:<20}{details[1]:<20}{details[2]:<8}{details[3]:<10}{details[4]:<15}")
    print("-" * 90)

def save_invoice(invoice_text, buyer_name):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")  # Use timestamp for uniqueness
    filename = f"Invoice_{buyer_name}_{timestamp}.txt"  # Removed random suffix
    file = open(filename, "w")
    file.write("\n".join(invoice_text))
    file.close()
    print(f"\nInvoice saved to: {filename}")

def append_invoice_copy(invoice_text):
    file = open("invoice_copy.txt", "a")
    file.write("\n".join(invoice_text))
    file.write("\n" + "-" * 50 + "\n")
    file.close()

def generate_invoice_text(name, product, company, qty, free, unit_price, transaction_type):
    total_units = qty + free
    total_cost = qty * unit_price
    invoice_text = [
        "=" * 45,
        f"{'INVOICE':^45}",
        "=" * 45,
        f"Transaction Type : {transaction_type}",
        f"Buyer Name       : {name}",
        f"Product          : {product}",
        f"Company          : {company}",
        f"Quantity         : {qty}",
        f"Free Units       : {free}",
        f"Total Units      : {total_units}",
        f"Unit Price       : {unit_price:.2f}",
        f"Total Cost       : {total_cost:.2f}",
        "=" * 45,
        "Thank you for your transaction!",
        "=" * 45
    ]
    return invoice_text

def print_and_save_invoice(name, product, company, qty, free, unit_price, transaction_type):
    invoice_text = generate_invoice_text(name, product, company, qty, free, unit_price, transaction_type)
    print("\n" + "\n".join(invoice_text))
    append_invoice_copy(invoice_text)
    if transaction_type.lower() == "sell":
        save_invoice(invoice_text, name)
# --------------------------- Main Program ---------------------------
FILENAME = "products.txt"
products = read_products(FILENAME)
print("\nLoaded Products:")
display_products(products)
running = True

while running:
    print("\n=== Admin Menu ===")
    print("1. Buy Product")
    print("2. Sell Product")
    print("3. Exit")
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue
    if choice == 1:
        display_products(products)
        buyer_name = input("Enter your name (admin): ")
        try:
            prod_id = int(input("Enter product ID to buy: "))
            if prod_id not in products:
                print("Invalid product ID.")
                continue
            qty = int(input("Enter quantity to buy: "))
            if qty <= 0:
                print("Quantity must be greater than 0.")
                continue
            current_qty = int(products[prod_id][2])
            unit_price = float(products[prod_id][3])
            free_items = qty // 3
            total_units = qty + free_items
            products[prod_id][2] = str(current_qty - qty)
            print(f"{qty} units bought. You received {free_items} free item(s).")
            print_and_save_invoice(
                buyer_name,
                products[prod_id][0],
                products[prod_id][1],
                qty,
                free_items,
                unit_price,
                transaction_type="Buy"
            )
            display_products(products)
        except ValueError:
            print("Invalid input. Please enter numeric values.")
    elif choice == 2:
        display_products(products)
        buyer_name = input("Enter customer name: ")
        try:
            prod_id = int(input("Enter product ID to sell: "))
            if prod_id not in products:
                print("Invalid product ID.")
                continue
            qty = int(input("Enter quantity to sell: "))
            if qty <= 0:
                print("Quantity must be greater than 0.")
                continue
            current_qty = int(products[prod_id][2])
            unit_price = float(products[prod_id][3])
            if qty > current_qty:
                print(f"Insufficient stock! Available: {current_qty}")
                print("Cannot proceed with the sale.")
                continue
            free_items = qty // 3
            products[prod_id][2] = str(current_qty - qty)
            print(f"Customer gets {free_items} free item(s).")
            print_and_save_invoice(
                buyer_name,
                products[prod_id][0],
                products[prod_id][1],
                qty,
                free_items,
                unit_price,
                transaction_type="Sell"
            )
            display_products(products)
            # Prompt for restocking after sale
            restock_after_sale = input("Do you want to restock this product now? (yes/no): ").strip().lower()
            if restock_after_sale == "yes":
                try:
                    restock_qty = int(input("Enter quantity to restock: "))
                    if restock_qty > 0:
                        products[prod_id][2] = str(int(products[prod_id][2]) + restock_qty)
                        print(f"Restocked {restock_qty} units of {products[prod_id][0]}.")
                        display_products(products)
                    else:
                        print("Invalid restock quantity.")
                except ValueError:
                    print("Invalid input. Restock canceled.")
        except ValueError:
            print("Invalid input. Please enter numeric values.")
    elif choice == 3:
        save_products(FILENAME, products)
        print("Thank you! All product data has been saved.")
        running = False
    else:
        print("Invalid choice. Please select 1, 2, or 3.")
print("\nFinal Product List:")
display_products(products)

 

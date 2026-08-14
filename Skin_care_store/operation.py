# operation.py
from write import save_invoice, append_invoice_copy
from read import read_products
 
def display_products(d):
    print("\n" + "-" * 90)
    print(f"{'ID':<4}{'Product Name':<20}{'Company':<20}{'Qty':<8}{'Price':<10}{'Country':<15}")
    print("-" * 90)
    for pid, details in d.items():
        print(f"{pid:<4}{details[0]:<20}{details[1]:<20}{details[2]:<8}{details[3]:<10}{details[4]:<15}")
    print("-" * 90)
 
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
 
def buy_product(products, buyer_name, prod_id, qty):
    if prod_id not in products:
        print("Invalid product ID.")
        return products
    current_qty = int(products[prod_id][2])
    unit_price = float(products[prod_id][3])
    if qty <= 0:
        print("Quantity must be greater than 0.")
        return products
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
    return products
 
def sell_product(products, buyer_name, prod_id, qty):
    if prod_id not in products:
        print("Invalid product ID.")
        return products
    current_qty = int(products[prod_id][2])
    unit_price = float(products[prod_id][3])
    if qty <= 0:
        print("Quantity must be greater than 0.")
        return products
    if qty > current_qty:
        print(f"Insufficient stock! Available: {current_qty}")
        return products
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
    return products
 
def restock_product(products, prod_id, restock_qty):
    if restock_qty > 0:
        products[prod_id][2] = str(int(products[prod_id][2]) + restock_qty)
        print(f"Restocked {restock_qty} units of {products[prod_id][0]}.")
    else:
        print("Invalid restock quantity.")
    return products

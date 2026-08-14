# write.py

def save_products(filename, d):
    file = open(filename, "w")
    for product in d.values():
        file.write(",".join(product) + "\n")
    file.close()

def save_invoice(invoice_text, buyer_name):
    from datetime import datetime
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

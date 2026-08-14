# read.py
def read_products(filename):
    d = {}
    try:
        file = open(filename, 'r')  # Open file manually
        data = file.readlines()
        file.close()  # Close it after reading
        item_id = 1
        for line in data:
            line = line.strip().split(",")
            if len(line) == 5:
                d[item_id] = line
                item_id += 1
    except FileNotFoundError:
        print("Error: File not found.")
    return d

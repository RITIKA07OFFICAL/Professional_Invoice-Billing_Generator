def calculate_subtotal(items):
    subtotal = 0
    for item in items:
        subtotal += item["price"] * item["qty"]
    return subtotal


def calculate_tax(subtotal, tax_rate):
    return subtotal * tax_rate


def calculate_total(subtotal, tax, discount):
    total = subtotal + tax - discount
    return total
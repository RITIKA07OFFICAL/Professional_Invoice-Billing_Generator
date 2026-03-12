from database import add_customer, get_customers, save_invoice, get_invoices
from billing_engine import calculate_subtotal, calculate_tax, calculate_total


def generate_invoice_number():
    invoices = get_invoices()
    return f"INV-{len(invoices)+1001}"


def create_customer():
    name = input("Customer Name: ")
    company = input("Company: ")
    email = input("Email: ")
    phone = input("Phone: ")

    customer = {
        "name": name,
        "company": company,
        "email": email,
        "phone": phone
    }

    add_customer(customer)
    print("Customer added successfully")


def create_invoice():

    customers = get_customers()

    if not customers:
        print("No customers found")
        return

    print("\nSelect Customer:")
    for i, c in enumerate(customers):
        print(i, c["name"])

    index = int(input("Enter customer index: "))
    customer = customers[index]

    items = []

    while True:
        name = input("Item name: ")
        price = float(input("Price: "))
        qty = int(input("Quantity: "))

        items.append({
            "name": name,
            "price": price,
            "qty": qty
        })

        more = input("Add another item? (y/n): ")
        if more.lower() != "y":
            break

    tax_rate = float(input("Tax rate (example 0.18 for 18%): "))
    discount = float(input("Discount: "))

    subtotal = calculate_subtotal(items)
    tax = calculate_tax(subtotal, tax_rate)
    total = calculate_total(subtotal, tax, discount)

    invoice_no = generate_invoice_number()

    invoice = {
        "invoice_no": invoice_no,
        "customer": customer["name"],
        "items": items,
        "subtotal": subtotal,
        "tax": tax,
        "discount": discount,
        "total": total
    }

    save_invoice(invoice)

    print("\n===== INVOICE =====")
    print("Invoice Number:", invoice_no)
    print("Customer:", customer["name"])

    for item in items:
        print(item["name"], item["qty"], item["price"])

    print("Subtotal:", subtotal)
    print("Tax:", tax)
    print("Discount:", discount)
    print("Total:", total)

    print("Invoice saved successfully")


def main():

    while True:

        print("\nInvoice Generator")
        print("1 Add Customer")
        print("2 Create Invoice")
        print("3 Exit")

        choice = input("Select option: ")

        if choice == "1":
            create_customer()

        elif choice == "2":
            create_invoice()

        elif choice == "3":
            break

        else:
            print("Invalid option")


if __name__ == "__main__":
    main()
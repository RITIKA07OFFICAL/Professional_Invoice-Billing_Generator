import json
import os


CUSTOMER_FILE = "customers.json"
INVOICE_FILE = "invoices.json"


def load_data(file):
    if os.path.exists(file):
        with open(file, "r") as f:
            return json.load(f)
    return []


def save_data(file, data):
    with open(file, "w") as f:
        json.dump(data, f, indent=4)


def add_customer(customer):
    customers = load_data(CUSTOMER_FILE)
    customers.append(customer)
    save_data(CUSTOMER_FILE, customers)


def get_customers():
    return load_data(CUSTOMER_FILE)


def save_invoice(invoice):
    invoices = load_data(INVOICE_FILE)
    invoices.append(invoice)
    save_data(INVOICE_FILE, invoices)


def get_invoices():
    return load_data(INVOICE_FILE)
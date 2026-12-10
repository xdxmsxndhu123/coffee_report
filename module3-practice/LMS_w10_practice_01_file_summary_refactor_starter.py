"""
Week 10 · Practice 1: Read a file and output a summary, then refactor into functions
Uptrail Data Career Programme · Module 3: Python & Version Control
STARTER FILE
Run in VS Code with your virtual environment active.
"""
# Data: harbour_orders_sample.csv (in this folder). Part A: a script. Part B: the same, as functions.

# Step 1: Part A, step 1: read the file with csv.DictReader and print how many
# rows it has.
import csv
with open("harbour_orders_sample.csv") as f:
    rows = list(csv.DictReader(f))
print(len(rows))


# Step 2: Part A, step 2: total revenue (quantity × unit_price), skipping rows
# that can't be converted; print the total and the skipped order IDs.
import csv
def total_revenue(path):
    total, skipped = 0, []
    with open(path) as f:
        for row in csv.DictReader(f):
            try:
                total += int(row["quantity"]) * float(row["unit_price"])
            except ValueError:
                skipped.append(row["order_id"])
    return round(total, 2), skipped
print(total_revenue("harbour_orders_sample.csv"))


# Step 3: Part A, step 3: revenue by store, highest first, printed as a neat
# table.
import csv
def revenue_by_store(path):
    by_store = {}
    with open(path) as f:
        for row in csv.DictReader(f):
            try:
                value = int(row["quantity"]) * float(row["unit_price"])
            except ValueError:
                continue
            by_store[row["store"]] = by_store.get(row["store"], 0) + value
    for store, rev in sorted(by_store.items(), key=lambda x: x[1], reverse=True):
        print(f"{store:<10} £{rev:,.2f}")
revenue_by_store("harbour_orders_sample.csv")


# Step 4: Part B: refactor into three functions (load_rows, line_value,
# revenue_by_store) with docstrings, then call them.
import csv
def load_rows(path):
    """Load rows from a CSV file and return a list of dictionaries."""
    with open(path) as f:
        return list(csv.DictReader(f))

def line_value(row):
    """Calculate the value of a line item."""
    try:
        return int(row["quantity"]) * float(row["unit_price"])
    except ValueError:
        return 0

def revenue_by_store(path):
    """Calculate revenue by store and print it as a neat table."""
    rows = load_rows(path)
    by_store = {}
    for row in rows:
        value = line_value(row)
        by_store[row["store"]] = by_store.get(row["store"], 0) + value
    for store, rev in sorted(by_store.items(), key=lambda x: x[1], reverse=True):
        print(f"{store:<10} £{rev:,.2f}")
revenue_by_store("harbour_orders_sample.csv")

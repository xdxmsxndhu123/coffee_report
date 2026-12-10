"""
Week 10 · Lesson 8: Reading and writing files
Uptrail Data Career Programme · Module 3: Python & Version Control
STARTER FILE
Run in VS Code with your virtual environment active.
"""

# Step 1: with open: open a file safely
with open("harbour_orders_sample.csv") as f:
    first_line = f.readline()
print(first_line)


# Step 2: csv.DictReader: each row as a dictionary
import csv
with open("harbour_orders_sample.csv") as f:
    rows = list(csv.DictReader(f))
print(len(rows))
print(rows[0])


# Step 3: Summarise: orders and revenue by store
import csv
by_store = {}
with open("harbour_orders_sample.csv") as f:
    for row in csv.DictReader(f):
        try:
            value = int(row["quantity"]) * float(row["unit_price"])
        except ValueError:
            continue
        by_store[row["store"]] = by_store.get(row["store"], 0) + value
for store, rev in sorted(by_store.items(), key=lambda x: x[1], reverse=True):
    print(f"{store:<10} £{rev:,.2f}")


# Step 4: Write the result to a new CSV
import csv
results = [("Leeds", 120.40), ("York", 88.30)]
with open("store_revenue.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["store", "revenue"])
        writer.writerows(results)
print(open("store_revenue.csv").read())


# Step 5: Plain text: append a line to a log
with open("run_log.txt", "a") as f:
    f.write("2026-01-12: summary created, 2 rows skipped\n")
with open("run_log.txt") as f:
    print(f.read())


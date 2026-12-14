"""
Week 10 · Practice 3: Add error handling to a script that crashes on bad input
Uptrail Data Career Programme · Module 3: Python & Version Control
STARTER FILE
Run in VS Code with your virtual environment active.
"""
# The original script (in the starter) crashes on row 18. Make it: skip and record bad rows,
# never use a bare except, and print a short data quality report at the end.

# Step 1: The original script crashes. Run it and read the traceback
# (uncomment it).
# This step raises an error on purpose. Uncomment the lines to see it, then comment them out again.
# import csv
# total = 0
# with open("harbour_orders_sample.csv") as f:
#     for row in csv.DictReader(f):
#         total += int(row["quantity"]) * float(row["unit_price"])
# print(total)

# Step 2: Your fixed version: catch ValueError, record bad rows with the
# reason, and report.

import csv
bad = []
total = 0
with open("harbour_orders_sample.csv") as f:
    for row in csv.DictReader(f):
        try:
            total += int(row["quantity"]) * float(row["unit_price"])
        except ValueError as e:
            bad.append(row["order_id"])
print(round(total, 2), "bad rows:", bad)

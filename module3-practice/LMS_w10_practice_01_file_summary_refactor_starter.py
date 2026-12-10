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



# Step 3: Part A, step 3: revenue by store, highest first, printed as a neat
# table.



# Step 4: Part B: refactor into three functions (load_rows, line_value,
# revenue_by_store) with docstrings, then call them.



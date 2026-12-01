"""
Week 10 · Lesson 5: lambda, map and filter
Uptrail Data Career Programme · Module 3: Python & Version Control
STARTER FILE
Run in VS Code with your virtual environment active.
"""

# Step 1: lambda: a small, unnamed function
add_vat = lambda net: round(net * 1.2, 2)
print(add_vat(10))

def add_vat_def(net):
    return round(net * 1.2, 2)
print(add_vat_def(10))


# Step 2: map: apply a function to every item
prices = [3.40, 2.20, 5.50]
with_vat = list(map(lambda p: round(p * 1.2, 2), prices))
print(with_vat)


# Step 3: filter: keep items that pass a test
orders = [6.80, 3.40, 12.20, 4.80, 15.60]
large = list(filter(lambda x: x >= 10,
orders))
print(large)

# Step 4: Sorting with a key: where lambdas shine
sales = [("Leeds", 10914), ("Hull", 5171), ("York", 7786)]
print(sorted(sales, key=lambda row: row[1], reverse=True))
print(max(sales, key=lambda row: row[1]))